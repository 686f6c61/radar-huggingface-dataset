# pinaltech/veil-otp

## Resumen

Veil OTP es un clasificador binario de ámbito muy concreto: decide si un número o cadena alfanumérica presente en un correo electrónico es el código de inicio de sesión, verificación o un solo uso (OTP) del mensaje. Lo desarrolla pinaltech y forma parte de la aplicación Picacho, donde alimenta la función "Settings → Local AI → Hide sign-in codes", que enmascara el código como `••••••` en asunto, cuerpo y notificaciones.

El modelo no es un transformer generativo, sino una red *bag-of-features* al estilo fastText: una capa oculta de 96 unidades y salida logística, con unos 6,3 millones de pesos cuantizados a enteros de 8 bits (un *scale* por fila, formato propietario `PICAOTP2`, 6,55 MB en un único archivo `otp-v2.bin`). La inferencia se ejecuta en el runtime propio de la app (`NativeModel`), sin dependencias de terceros, y el modelo se descarga bajo demanda verificando tamaño y SHA-256.

Su relevancia radica en la combinación de tamaño mínimo (6,55 MB, apto para cualquier equipo), cobertura de 45 idiomas con dígitos en múltiples sistemas de escritura (ASCII, ancho completo, arábigo-índicos, persas, devanagari, bengalíes y tailandeses) y un pipeline de extracción de candidatos y características diseñado explícitamente para descartar falsos positivos habituales en correo: códigos postales, importes, fechas, números de teléfono o referencias de pedido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red bag-of-features tipo fastText (1 capa oculta de 96 unidades + salida logística) |
| Parametros totales | ~6,3 millones de pesos (entrenables), almacenados como enteros de 8 bits con escala por fila |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (no aplica: modelo de clasificación sobre características, no generativo; el pipeline usa ventanas de 200 caracteres y el asunto completo) |
| Tipos de cuantizacion | Cuantización propietaria a 8 bits con escala por fila (formato `PICAOTP2`, archivo de 6,55 MB) |
| Idiomas soportados | 45 idiomas, entre ellos inglés, español, alemán, francés, portugués, italiano, neerlandés, sueco, polaco, japonés, chino simplificado y tradicional, coreano, ruso, ucraniano, turco, árabe, persa, hebreo, hindi, bengalí, indonesio, malayo, vietnamita, tailandés, griego, checo, eslovaco, danés, noruego, finés, rumano, húngaro, catalán, croata, búlgaro, tagalo, suajili, estonio, letón, lituano, esloveno, urdú, tamil, telugu y maratí |
| Licencia | MIT |
| Formato de pesos | Binario propio `PICAOTP2` (`otp-v2.bin`); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo se apoya en un pipeline determinista en tres fases previo a la clasificación. Primero, un buscador en dos pasadas localiza candidatos numéricos o alfanuméricos con patrones definidos: 2-4 grupos separados por guiones de 3-6 letras mayúsculas y dígitos con al menos una letra (`BAJ6K-654XM`), tres grupos de 2 dígitos (`48 29 13`), dos grupos de 3-4 dígitos (`482 913`, `482-913`, `A1B 2C3`), 4-10 letras mayúsculas y dígitos (`AB12CD`, `482913`), 4-10 dígitos en cualquier escritura (`４８２９１３`, `٤٨٢٩١٣`), opcionalmente con prefijo corto (`G-482913`), y 4-8 caracteres individuales separados por espacios, guiones o saltos de línea (`4 8 2 9 1 3`, `4\n8\n2\n9\n1\n3`). Los candidatos pueden tocar texto en chino, japonés o coreano, pero no letras latinas ni otros dígitos; se descartan partes de teléfonos, fechas e importes.

Segundo, se tokeniza en palabras (secuencias de letras, marcas y dígitos) y las escrituras sin espacios (chino, kana japonés, tailandés, lao, jemer, birmano) se dividen en pares solapados de caracteres. Tercero, se construye un vector de características por candidato: palabras anteriores y posteriores y sus cuatro primeras letras, pares de palabras, caracteres adyacentes, forma normalizada (`999999`, `9 9 9 9 9 9`, `A-999999`), indicadores de año, número redondo, cero inicial, monotonicidad, repetición, unidad y palabra-dígito, posición en el documento, palabras y bigramas del asunto y los **conceptos** de `lexicon_v2.json` (code, verify, sign in, one-time, expiry, don't share, enter, order, money, shipping, contact, promotion, reference, address, digest, stats, tech, link-only, travel/events, physical/non-auth access) en ventanas de 200 caracteres, en la misma línea, en la misma frase y en la línea de etiqueta previa para códigos en línea propia. Se añaden señales estructurales suaves para códigos postales estadounidenses (`ST ZIP`, `ST, US ZIP`) e internacionales, frases `"X code"` no OTP, URL, direcciones de correo, líneas de copyright, pies de página, direcciones postales, divisas y cabeceras de digest. Todo se hashea en 65.536 slots.

Sobre ese vector se entrena la red de una capa oculta y salida logística; un candidato con puntuación igual o superior a 0,55 se etiqueta como código. Los datos de entrenamiento son completamente sintéticos (`data.py`, `data_neg.py`, `data_extra.py`): mensajes de inicio de sesión composicionales y de plantilla (códigos con caracteres separados, correos con magic link + OTP, OTP bancarios 3D Secure) en 45 idiomas, y negativos abundantes con números que no son códigos (digests de Quora y boletines, códigos postales, correos de verificación sin código, códigos de confirmación de hotel/vuelo/Airbnb/eventos, promociones, códigos de taquilla, WiFi, puerta, parking, aula, POS, pedidos, facturas, seguimientos, referencias, códigos de error de GitHub/CI y claves de licencia). No se documenta uso de RLHF o DPO, ni cifras de tokens ni composición porcentual del dataset. El entrenamiento se ejecuta con `train.py` (PyTorch con CUDA si está disponible, o NumPy puro en CPU); `parity.json` verifica la paridad entre el código de entrenamiento y la implementación en Rust (`cargo test matches_the_training_code`).

## Capacidades

- Clasificación binaria de candidatos numéricos y alfanuméricos como código de inicio de sesión, verificación u OTP dentro de un correo electrónico.
- Detección de códigos en formatos variados: grupos separados por guiones, espacios o saltos de línea, códigos con prefijo corto, códigos alfanuméricos y códigos cuyas partes están repartidas en celdas de tabla o elementos HTML con márgenes CSS.
- Reconocimiento de dígitos en ASCII, ancho completo, arábigo-índicos, persas, devanagari, bengalíes y tailandeses.
- Segmentación de escrituras sin espacios (chino, kana japonés, tailandés, lao, jemer, birmano) mediante pares de caracteres solapados.
- Descarte de falsos positivos típicos: códigos postales de EE. UU. e internacionales, importes y divisas, fechas, números de teléfono, direcciones, líneas de copyright, pies de página, cabeceras de digest, referencias de pedido y seguimiento, claves de licencia y códigos de error técnicos.
- Cobertura de 45 idiomas con indicadores léxicos multilingües (code, verify, sign in, one-time, expiry, etc.).
- Capacidad de copiar el código en ASCII: la acción "Copy Code" de la app normaliza a dígitos ASCII.
- No es un modelo generativo: no produce texto, no razona de forma abierta, no hace tool calling ni tiene modo de razonamiento.

## Casos de uso

- Enmascarado de códigos en clientes de correo: integrado en Picacho, el modelo identifica el OTP y lo sustituye por `••••••` en el asunto, el cuerpo y las notificaciones, reduciendo la exposición a hombro y a capturas de pantalla accidentales.
- Filtrado de extracciones automáticas de OTP: en pipelines que extraen códigos para rellenado automático, el modelo actúa como pre-filtro para evitar que se capture un código postal, un importe o una referencia de pedido en lugar del código real.
- Seguridad en visualización de correo en entornos compartidos: sistemas de quiosco o pantallas compartidas pueden ocultar códigos de inicio de sesión sin depender de servicios en la nube, ya que el modelo pesa 6,55 MB y corre localmente.
- Procesamiento conforme a privacidad en dispositivos de usuario: al ejecutarse en el runtime nativo de la app y no requerir red, encaja en escenarios donde no se quiere enviar el contenido del correo a terceros.
- Análisis de correo multilingüe: la cobertura de 45 idiomas y de escrituras árabe, persa, devanagari, bengalí, tailandesa, china, japonesa y coreana permite usarlo en cuentas con correos en distintos idiomas sin configurar reglas por idioma.
- Detección de códigos bancarios 3D Secure: el entrenamiento incluye específicamente OTP de banca 3D Secure, útil en aplicaciones que quieren destacar o proteger esos mensajes frente a otro tráfico.
- Pre-procesado para moderación o auditoría: clasificar mensajes con códigos permitiría a un sistema de cumplimiento aplicar políticas distintas (por ejemplo, retención reducida) a correos con credenciales efímeras.
- Evaluación de calidad de extracción en un backend: la paridad garantizada entre `features.py` y `src/manage/local_ai/otp.rs`, más `parity.json`, permite usarlo como referencia reproducible en pruebas de regresión de sistemas de extracción de códigos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Sí se documenta un umbral operativo de decisión (puntuación logística igual o superior a 0,55) y la existencia de `parity.json`, un conjunto de paridad con candidatos, características, vectores y puntuaciones para mensajes en varios idiomas y escrituras, verificado por `cargo test matches_the_training_code`. No hay cifras de precisión, recall, F1 ni comparación con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en cualquier escenario; el archivo de pesos mide 6,55 MB (6,3 millones de pesos a 8 bits) y el runtime es una red de una capa oculta de 96 unidades más un hashing a 65.536 slots.
- GPU recomendadas: no disponible; el modelo está pensado para ejecución en CPU dentro de la aplicación. El entrenamiento sí admite CUDA (PyTorch) o CPU (NumPy puro).
- Cabe en cualquier GPU de consumo y en equipos sin GPU: al ser un modelo de 6,55 MB y ejecutarse en el runtime nativo de Picacho, no se requieren aceleradores.
- Opciones de despliegue: runtime propio `NativeModel` (`src/manage/local_ai/runtime.rs`) con formato propietario `PICAOTP2`. No está disponible en vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos en safetensors ni GGUF.
- Latencia y throughput estimados: no disponibles. El pipeline implicado (búsqueda de candidatos en dos pasadas, tokenización, características con hashing) sugiere ejecución por mensaje en CPU, pero no se aportan métricas.

## Comparativa con modelos similares

No se han identificado en la información proporcionada modelos comparables de clasificación de OTP en correo electrónico con licencia abierta y despliegue local. La comparativa se limita a la categoría genérica:

| Aspecto | Veil OTP | Alternativas de la misma categoría |
|---|---|---|
| Tarea | Clasificación binaria de candidatos OTP en correo | No disponible |
| Parametros | ~6,3 M (8 bits, 6,55 MB) | No disponible |
| Contexto | No aplica (clasificación por candidato) | No disponible |
| Idiomas | 45, con varios sistemas de dígitos | No disponible |
| Licencia | MIT | No disponible |
| Disponibilidad | Hugging Face, `otp-v2.bin` | No disponible |

## Limitaciones y advertencias

- Es un clasificador de una tarea concreta: no genera texto, no responde preguntas y no sirve para otras tareas de NLP.
- Los datos de entrenamiento son completamente sintéticos; el rendimiento en correo real de producción puede diferir de la precisión implícita en el entrenamiento, y no hay cifras públicas de precisión o recall.
- Riesgo de falsos positivos y negativos en casos límite: códigos de 4-10 dígitos conviven con importes, referencias y extensiones; el umbral de 0,55 es único y no se documenta calibración por idioma o por tipo de correo.
- Dependencia del léxico: `lexicon_v2.json` está compilado en la aplicación (Rust), de modo que cualquier cambio de léxico exige actualizar la app además del modelo; un desajuste entre versión de la app y modelo puede alterar el comportamiento.
- Limitaciones de contexto y estructura: el pipeline usa ventanas de 200 caracteres, la línea, la frase y las palabras adyacentes; indicadores muy alejados del candidato pueden no tener peso.
- Requiere integración específica: al usar un formato binario propietario (`PICAOTP2`) y un runtime propio, no se integra directamente en servidores de inferencia estándar.
- Licencia MIT: permite uso comercial y modificación con atribución, pero el autor no ofrece garantías ni asume responsabilidad sobre errores de clasificación.
- Privacidad en el despliegue: el modelo se descarga de Hugging Face la primera vez que se activa la función, con verificación de tamaño y SHA-256; sin conexión a Hugging Face no se puede obtener el archivo.
- No se especifican sesgos por idioma o escritura, más allá de que ciertos patrones estructurales (códigos postales de EE. UU., formatos internacionales) tienen tratamiento específico en las características.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pinaltech/veil-otp
- Repositorio de código de Picacho referenciado en la model card: `src/manage/local_ai/mod.rs`, `src/manage/local_ai/runtime.rs`, `src/manage/local_ai/otp.rs` (sin URL pública en la información disponible)
- Ficheros de entrenamiento citados: `train.py`, `features.py`, `lexicon_v2.json`, `lexicon.json`, `parity.json`, `data.py`, `data_neg.py`, `data_extra.py` (sin URL pública en la información disponible)
- Paper, blog o demo: no disponible

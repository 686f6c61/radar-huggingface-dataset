# pinaltech/veil-otp

## Resumen

Veil OTP es un clasificador binario de código de un solo uso (OTP) desarrollado por pinaltech para la aplicación de correo Picacho. Su función es decidir si un número o cadena alfanumérica presente en un correo electrónico es un código de inicio de sesión, verificación o un solo uso, de modo que la aplicación pueda ocultarlo como `••••••` en el asunto, el cuerpo del mensaje y las notificaciones. No es un modelo generativo: es un clasificador ligero de bolsa de características (estilo fastText) que puntúa candidatos extraídos del texto.

Técnicamente es una red de una capa oculta de 32 unidades y salida logística, con aproximadamente 1.050.000 pesos almacenados como enteros de 8 bits con una escala por fila (formato `PICAOTP2`, 1,18 MB). El modelo se ejecuta en el runtime nativo de Picacho (`NativeModel`), no en un framework de inferencia estándar, y se descarga bajo demanda desde Hugging Face con verificación de tamaño y SHA-256. Su relevancia radica en que resuelve un problema muy concreto de privacidad en clientes de correo con un modelo de ~1 MB que cabe en cualquier dispositivo, incluidos móviles, y que cubre más de 35 idiomas y varios sistemas de dígitos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de bolsa de características (fastText): una capa oculta de 32 unidades y salida logística |
| Parametros totales | ~1.050.000 pesos (enteros de 8 bits con escala por fila) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (clasificador por candidato, no generativo) |
| Tipos de cuantizacion | Pesos de 8 bits con escala por fila (formato `PICAOTP2`, 1,18 MB) |
| Idiomas soportados | Inglés, español, alemán, francés, portugués, italiano, neerlandés, sueco, polaco, japonés, chino (simplificado y tradicional), coreano, ruso, ucraniano, turco, árabe, persa, hebreo, hindi, bengalí, indonesio, malayo, vietnamita, tailandés, griego, checo, eslovaco, danés, noruego, finés, rumano, húngaro, catalán, croata, búlgaro, tagalo y suajili |
| Licencia | MIT |
| Formato de pesos | `otp-v2.bin` (formato propio `PICAOTP2`); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo no es un transformer ni un modelo de lenguaje: es un clasificador de bolsa de características al estilo fastText con una capa oculta de 32 unidades y una salida logística. El pipeline de inferencia consta de tres etapas: un buscador en dos pasadas que localiza candidatos numéricos (grupos con guiones, dígitos en cualquier script, caracteres separados por espacios o saltos de línea, etc.), una tokenización en palabras y bigramas de caracteres para scripts sin espacios (chino, japonés, tailandés, lao, jemer, birmano) y la extracción de características que se hash en 32.768 posiciones. Las características incluyen palabras vecinas, forma normalizada del candidato, indicadores estructurales (posición en el documento, línea propia, asunto) y conceptos de un léxico (`lexicon_v2.json`) como código, verificar, inicio de sesión, caducidad, no compartir, pedido, dinero, envío, promoción, etc. Un candidato con puntuación igual o superior a 0,5 se clasifica como código.

El entrenamiento es determinista y se realiza con NumPy (`train.py`) sobre correo sintético generado por `data.py` y `data_neg.py`: 400.000 mensajes y aproximadamente 1,68 millones de candidatos, con dropout léxico y ponderación de ejemplos difíciles en dos etapas. Los datos incluyen correos de inicio de sesión en los idiomas listados (también con códigos partidos en caracteres) y correos llenos de números que no son códigos (resúmenes de Quora y boletines, códigos postales de EE. UU. e internacionales, correos de enlace mágico sin código, pedidos, facturas, referencias de seguimiento, códigos de error de CI, teléfonos, direcciones, cupones, claves de licencia, etc.). El léxico se compiló en la aplicación (`src/manage/local_ai/otp.rs`), por lo que cualquier cambio en el léxico exige actualizar tanto la app como el modelo.

## Capacidades

- Clasificación binaria de candidatos numéricos o alfanuméricos como código OTP o no OTP.
- Detección de códigos en múltiples formatos: grupos con guiones (`BAJ6K-654XM`), grupos de dos dígitos (`48 29 13`), grupos de 3-4 dígitos o alfanuméricos (`482 913`, `A1B 2C3`), cadenas de 4-10 caracteres alfanuméricos, dígitos en cualquier script (ASCII, ancho completo, árabe-índico, persa, devanagari, bengalí, tailandés) y caracteres individuales separados por espacios, guiones o saltos de línea.
- Soporte multilingüe en más de 35 idiomas, con segmentación específica para scripts sin espacios.
- Uso de características contextuales: palabras vecinas, asunto, posición en el documento, número de candidatos y conceptos léxicos en ventanas de 200 caracteres, misma línea, misma frase y línea de etiqueta previa.
- Señales estructurales suaves para descartar falsos positivos: pares `ST ZIP` de EE. UU., frases `"X code"` no OTP, URL, líneas de copyright, monedas y cabeceras de resumen.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni modo de pensamiento: es exclusivamente un clasificador.

## Casos de uso

- Ocultación de códigos en clientes de correo: Picacho integra el modelo en la ruta `Settings → Local AI → Hide sign-in codes` para enmascarar como `••••••` el código en el asunto, el cuerpo y las notificaciones, evitando que quede visible en pantallas o capturas.
- Filtrado de notificaciones push: al clasificar el candidato antes de mostrar la notificación, se puede sustituir el código por máscara y reducir la exposición en pantallas de bloqueo.
- Detección de códigos en correos multilingües: el soporte de más de 35 idiomas y de dígitos en varios scripts permite procesar bandejas con correos de servicios internacionales sin reglas específicas por idioma.
- Extracción previa a la copia automática: la función "Copy Code" de Picacho puede usar la puntuación del modelo para elegir el candidato correcto y copiarlo en dígitos ASCII.
- Reducción de falsos positivos en correos con muchos números: al descartar códigos postales, importes, referencias de pedido, cupones o claves de licencia, el modelo evita enmascarar números que el usuario necesita ver.
- Procesamiento local en dispositivos con recursos limitados: con 1,18 MB de pesos y un runtime nativo, el modelo se ejecuta en móviles y equipos de escritorio sin GPU ni dependencias de frameworks de inferencia.
- Auditoría de privacidad en pipelines de correo: puede integrarse como paso de clasificación en un servidor de correo para marcar mensajes que contienen códigos OTP antes de almacenarlos o reenviarlos.

## Benchmarks y rendimiento

| Evaluación | Precisión | Recuperación | Mensajes exactamente correctos |
|---|---|---|---|
| Plantillas inglesas (y de script latino) reservadas | 100,0% | 98,6% | 99,5% |
| Plantillas reservadas en los demás idiomas | 100,0% | 98,2% | 99,3% |
| Suite del mundo real (Quora, ZIP, enlaces de autenticación, códigos partidos) | 100,0% | 100,0% | 100,0% (86/86) |

Las evaluaciones se realizaron sobre 6.000 mensajes por conjunto construidos con plantillas excluidas del entrenamiento y sobre una suite independiente de 86 casos reales (`eval_real.py`). El autor advierte que el léxico se escribió conociendo todas las plantillas, por lo que la fila de otros idiomas es optimista para lenguas no vistas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB; el archivo de pesos ocupa 1,18 MB y el modelo se ejecuta en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU en dispositivos móviles y de escritorio.
- Cabe en cualquier GPU consumer y en dispositivos sin GPU.
- Opciones de despliegue: runtime nativo de Picacho (`NativeModel` en `src/manage/local_ai/runtime.rs`); no hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de modelos comparables publicados en la información proporcionada. Veil OTP es un clasificador específico de OTP integrado en una aplicación concreta, sin alternativas equivalentes documentadas en la ficha.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Veil OTP (pinaltech) | ~1,05 M | no aplica (clasificador) | MIT | Hugging Face, formato `PICAOTP2` |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El léxico se construyó conociendo todas las plantillas de entrenamiento, por lo que el rendimiento en idiomas o formulaciones no vistas puede ser inferior al reportado.
- El modelo está diseñado para correo de inicio de sesión; su comportamiento en otros dominios (mensajes de chat, SMS, documentos) no está evaluado.
- No es un modelo generativo ni un LLM: no puede razonar, resumir ni responder preguntas.
- El formato de pesos es propietario (`PICAOTP2`) y el runtime es el nativo de Picacho; no hay herramientas estándar de inferencia publicadas.
- Cualquier cambio en el léxico requiere actualizar la aplicación además del modelo, lo que limita su reutilización independiente.
- La licencia MIT permite uso comercial, pero el modelo depende de la aplicación Picacho para su despliegue práctico.
- Riesgo de alucinación no aplica como tal, pero sí existe riesgo de falsos positivos y falsos negativos en candidatos ambiguos (por ejemplo, números que coinciden con códigos postales o referencias).
- La información disponible no detalla sesgos por idioma ni comportamiento en correos con codificaciones mixtas.

## Enlaces

- Hugging Face: https://huggingface.co/pinaltech/veil-otp
- Repositorio de Picacho (referenciado en la model card): `src/manage/local_ai/mod.rs`, `src/manage/local_ai/runtime.rs`, `src/manage/local_ai/otp.rs`
- Archivos de entrenamiento y evaluación mencionados: `train.py`, `data.py`, `data_neg.py`, `features.py`, `lexicon_v2.json`, `parity.json`, `eval_real.py`
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.

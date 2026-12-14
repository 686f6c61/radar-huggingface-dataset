# shibuya03/ja-pii-masker-30m

## Resumen

ja-pii-masker-30m es un modelo de clasificación de tokens especializado en la detección y enmascarado de información personal identificable (PII) en textos en japonés, con soporte parcial para texto mixto japonés-inglés. Lo desarrolla el autor independiente shibuya03 y se construye mediante ajuste fino del modelo base sbintuitions/modernbert-ja-30m, un ModernBERT japonés de aproximadamente 37 millones de parámetros. El modelo resuelve un problema concreto: identificar doce categorías de PII (nombres, direcciones, teléfonos, correos, fechas de nacimiento, números de identificación fiscal y financieros, IP, pasaporte y permiso de conducir) antes de que el texto se envíe a un LLM externo, se registre en logs o se comparta con terceros.

Su relevancia actual radica en el tamaño reducido y la eficiencia: al contar con solo 37 millones de parámetros, funciona en CPU sin GPU a unos 8 ms por frase (medido en un Ryzen 7 7700X3D con 4 hilos), y dispone de versiones ONNX e int8 que reducen la latencia a unos 2 ms por frase en navegador mediante transformers.js. Esto lo hace apto para despliegues en el borde, extensiones de navegador y preprocesado en tiempo real de flujos de texto.

El modelo se distribuye con licencia MIT, incluye scripts de posprocesado (`pii.py` en Python y `pii.js` en JavaScript) que gestionan la eliminación de tratamientos honoríficos y la reconstrucción de fragmentos numéricos, y ofrece funcionalidad de pseudonimización reversible: los mismos valores reciben el mismo identificador, de modo que un LLM externo puede razonar sobre el texto enmascarado y el resultado se restaura después localmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder, token classification) |
| Parametros totales | 36.777.753 (~37M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base ModernBERT-ja-30m) |
| Tipos de cuantizacion | ONNX float32 (`onnx/model.onnx`) e int8 (`onnx/model_quantized.onnx`) |
| Idiomas soportados | japones (principal), ingles (texto mixto) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |
| Etiquetas (labels) | PERSON, ADDRESS, POSTAL_CODE, PHONE, EMAIL, BIRTHDATE, MYNUMBER, CREDIT_CARD, BANK_ACCOUNT, IP_ADDRESS, PASSPORT, DRIVER_LICENSE |
| Tarea | token-classification (NER) |
| Modelo base | sbintuitions/modernbert-ja-30m |
| Dataset de entrenamiento | shibuya03/ja-pii-masking-synth |
| Tamano del repositorio | 0,3 GB |
| Descargas en el Hub | 111 |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT afinado para clasificación de tokens (etiquetado BIO de doce categorías de PII). ModernBERT introduce mejoras sobre el transformer encoder clásico, como atención con rotación posicional (RoPE), capas alternas de atención local y global, y un preentrenamiento con contexto extendido; el modelo base japonés de 30M de parámetros aporta el conocimiento lingüístico del japonés sobre el que se realiza el ajuste fino supervisado.

El entrenamiento se llevó a cabo sobre el dataset sintético shibuya03/ja-pii-masking-synth, compuesto por plantillas con PII falsa. Según la model card, los datos de evaluación se generaron de forma independiente con un LLM (Claude) frase a frase para evitar la fuga de plantillas, y se dividieron en dos conjuntos: test (250 frases, usado durante el desarrollo) y blind (300 frases, creado en una sesión distinta y no empleado para ajustar el modelo). Aproximadamente el 25 % de las frases de evaluación son señuelos sin PII (números de pedido, nombres de famosos, topónimos, ejemplos de formulario), lo que penaliza los falsos positivos. El modelo se entrena explícitamente para no enmascarar personajes históricos, empresas, topónimos aislados ni códigos de producto. No se documenta en la información disponible el uso de RLHF, DPO ni el número exacto de tokens de entrenamiento.

## Capacidades

- Detección de doce tipos de PII en japonés: nombres de persona (kanji, kana, romaji, nombres extranjeros, furigana, apodos), direcciones completas (prefectura a edificio y número de habitación, incluida notación romaji), códigos postales, teléfonos (con +81, paréntesis, ancho completo, notación leída en voz alta), correos electrónicos, fechas de nacimiento (era occidental, era japonesa, formato de 8 dígitos), número de tarjeta de residencia (My Number, 12 dígitos), tarjetas de crédito, cuentas bancarias, direcciones IPv4/IPv6, números de pasaporte y de permiso de conducir.
- Enmascarado con reemplazo por etiqueta (`mask`) y pseudonimización reversible (`pseudonymize`/`restore`): los mismos valores reciben el mismo identificador numerado, preservando la coherencia referencial para el LLM.
- Detección de entidades (`find`) que devuelve posiciones, etiqueta y texto original.
- Posprocesado integrado en `pii.py`: recorte de tratamientos honoríficos (さん, 様) fuera del span de PERSON y fusión de fragmentos numéricos partidos por la tokenización.
- Soporte de tool calling / function calling: no aplica (es un modelo de clasificación de tokens, no generativo).
- Soporte de agentes y razonamiento multi-paso: no aplica directamente; se usa como componente de preprocesado en pipelines de agentes.
- Capacidades multilingües: japonés nativo y texto mixto japonés-inglés (nombres en romaji, correos, direcciones en romaji).
- Capacidad especial: ejecución en navegador y Node.js vía ONNX/transformers.js, con la entrada sin salir del cliente.

## Casos de uso

- Preprocesado antes de enviar texto a un LLM externo: el modelo enmascara o pseudonimiza la PII en local y permite restaurar la respuesta tras recibirla del proveedor, de modo que datos personales nunca salen de la infraestructura propia. Es adecuado por su latencia de 2-8 ms por frase y su funcionamiento en CPU.
- Anonimización de logs y trazas de aplicación: se puede integrar en el pipeline de logging para sustituir nombres, correos y teléfonos por etiquetas antes de persistir los registros, cumpliendo requisitos de minimización de datos.
- Saneado de historiales de chat y tickets de soporte: antes de compartir conversaciones con equipos de analítica o de entrenar modelos, el modelo detecta y elimina PII en japonés con una tasa de ocultación (overlap recall) del 97,3 % en el conjunto blind.
- Extensión de navegador o widget web: gracias a la versión ONNX int8 y a transformers.js, el enmascarado se ejecuta en el cliente sin enviar texto al servidor, útil en formularios y editores web.
- Cumplimiento normativo en el tratamiento de datos japoneses: detección de My Number, números de pasaporte, permiso de conducir y cuentas bancarias para flujos de revisión y auditoría de datos personales bajo la ley japonesa de protección de información personal.
- Enmascarado en pipelines de CI/CD y pruebas: sustituir PII en fixtures y datasets de prueba antes de publicarlos en repositorios, evitando fugas accidentales de datos reales.
- Procesamiento por lotes en servidores sin GPU: al requerir solo CPU, permite anonimizar grandes volúmenes de documentos en máquinas modestas con un throughput estimado de unas 125-500 frases por segundo por núcleo según la versión (float32 vs int8).

## Benchmarks y rendimiento

Evaluación propia del autor sobre frases generadas con LLM, sin plantillas:

| Metrica | test (250 frases) | blind (300 frases) |
|---|---|---|
| F1 de coincidencia exacta | 0,964 | 0,889 |
| Precision | 0,953 | 0,863 |
| Recall | 0,975 | 0,917 |
| Overlap recall (PII ocultada) | 1,000 | 0,973 |

F1 por etiqueta en el conjunto blind:

| Etiqueta | F1 | Instancias |
|---|---|---|
| PERSON | 0,88 | 213 |
| ADDRESS | 0,77 | 48 |
| POSTAL_CODE | 0,86 | 17 |
| PHONE | 0,96 | 57 |
| EMAIL | 0,99 | 36 |
| BIRTHDATE | 0,91 | 39 |
| MYNUMBER | 1,00 | 6 |
| CREDIT_CARD | 0,95 | 10 |
| BANK_ACCOUNT | 0,80 | 13 |
| IP_ADDRESS | 0,82 | 23 |
| PASSPORT | 0,89 | 12 |
| DRIVER_LICENSE | 1,00 | 7 |

Comparativa del autor con otros modelos de PII japoneses (métrica a nivel de carácter, CPU 6 hilos):

| Modelo | Parametros | Char F1 (blind) | Recall (blind) | >=80% PII ocultada | ms/frase |
|---|---|---|---|---|---|
| ja-pii-masker-30m | 37M | 0,966 | 0,974 | 0,956 | 6 |
| ja-pii-masker-130m | 132M | 0,964 | 0,973 | 0,950 | 29 |
| CheezOne/pii-detector-...-small | 149M | 0,848 | 0,800 | 0,792 | 23 |
| OpenMed-PII-Japanese-BigMed-Large-560M-v1 | 560M | 0,795 | 0,727 | 0,669 | 73 |
| OpenMed-PII-Japanese-NomicMed-Large-395M-v1 | 395M | 0,779 | 0,713 | 0,543 | 101 |

En el conjunto derivado de ai4privacy (1.000 frases de validación japonesa, no vistas durante el entrenamiento), el modelo obtiene char F1 de 0,967 y recall de 0,969, frente a 0,934 del modelo de 130M y 0,998 del modelo de CheezOne (que probablemente se entrenó con datos de la misma familia). El autor advierte que el conjunto blind favorece a sus propios modelos por haber sido generado para su evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en float32 (37M de parámetros, ~150 MB de pesos más activaciones); el modelo cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU. En caso de usar GPU, cualquier tarjeta con 1-2 GB de VRAM (GTX 1050, RTX 3050, etc.) es suficiente. Para alto throughput, A100/H100 no aportan ventaja significativa frente a CPU por el reducido tamaño.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en Raspberry Pi y navegadores.
- Opciones de despliegue: transformers (pipeline de token-classification), ONNX Runtime, transformers.js (navegador y Node.js), llama.cpp/Ollama no aplican (no es un modelo generativo); vLLM/TGI no están pensados para token-classification de este tamaño.
- Latencia y throughput: ~8 ms por frase en CPU (Ryzen 7 7700X3D, 4 hilos, float32); ~2 ms por frase con ONNX int8; 6 ms por frase en la comparativa del autor (CPU 6 hilos). El modelo de 130M tarda 29 ms por frase en las mismas condiciones.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Char F1 (blind) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ja-pii-masker-30m | 37M | PII japones, 12 etiquetas, ONNX | 0,966 | MIT | Hugging Face, demo Space |
| ja-pii-masker-130m | 132M | PII japones, misma familia | 0,964 | MIT (segun repositorio) | Hugging Face |
| CheezOne/pii-detector-chinese-japanese-korean-english-small | 149M | PII multilingue CJKE | 0,848 | no disponible | Hugging Face |
| OpenMed-PII-Japanese-BigMed-Large-560M-v1 | 560M | PII medico japones | 0,795 | no disponible | Hugging Face |
| OpenMed-PII-Japanese-NomicMed-Large-395M-v1 | 395M | PII medico japones | 0,779 | no disponible | Hugging Face |

El modelo de 30M ofrece el mejor equilibrio tamaño-rendimiento de la comparativa: supera en F1 a modelos entre 4 y 15 veces más grandes con una latencia entre 4 y 17 veces menor. La contrapartida es que su ámbito se limita al japonés y a las doce etiquetas definidas, mientras que alternativas como CheezOne cubren más idiomas y las de OpenMed están orientadas a dominios médicos.

## Limitaciones y advertencias

- Ámbito lingüístico restringido: está diseñado para japonés y texto mixto japonés-inglés; su rendimiento en otros idiomas no está documentado.
- Dependencia de datos sintéticos: el entrenamiento usa plantillas con PII falsa, lo que puede generar un sesgo hacia formatos típicos y un rendimiento inferior en textos reales con estructuras atípicas.
- Falsos negativos en direcciones y nombres: el F1 por etiqueta en el conjunto blind baja a 0,77 en ADDRESS y 0,80 en BANK_ACCOUNT, por lo que en producción conviene complementar con reglas o revisión humana para datos sensibles.
- Riesgo de fuga por fragmentación: aunque `pii.py` fusiona fragmentos numéricos, un uso directo del pipeline de transformers sin ese posprocesado puede dejar partes de números sin enmascarar.
- Evaluación autoproducida: los conjuntos test y blind fueron generados por el propio autor con un LLM, lo que puede introducir sesgos de estilo; la comparativa con otros modelos se realizó con métricas a nivel de carácter y no es directamente equiparable a los F1 por entidad.
- Licencia MIT: permite uso comercial sin restricciones, pero el autor no ofrece garantías; para cumplimiento normativo estricto se recomienda auditar el modelo con datos propios.
- No es un modelo generativo: no realiza razonamiento ni tool calling; su función es exclusivamente el etiquetado de tokens.
- El modelo base sbintuitions/modernbert-ja-30m puede tener su propia licencia; conviene verificar sus términos antes de un uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shibuya03/ja-pii-masker-30m
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-30m
- Version de 130M: https://huggingface.co/shibuya03/ja-pii-masker-130m
- Dataset de entrenamiento: https://huggingface.co/datasets/shibuya03/ja-pii-masking-synth
- Demo en el navegador (Space): https://huggingface.co/spaces/shibuya03/ja-pii-masker
- Codigo en GitHub: https://github.com/shibu003/ja-pii-masker
- Archivos del Space (incluye `pii.js`): https://huggingface.co/spaces/shibuya03/ja-pii-masker/tree/main

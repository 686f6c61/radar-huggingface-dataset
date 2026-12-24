# RobTeam/Robik-1-Flash-Lite-Test-GGUF

## Resumen

Robik-1-Flash-Lite-Test-GGUF es el repositorio de cuantizaciones GGUF de Robik-1-Flash-Lite-Test, un modelo de lenguaje conversacional de 84,6 millones de parámetros desarrollado por RobTeam. Está pensado para ejecutarse en llama.cpp, Ollama y LM Studio, y se distribuye en 15 variantes que van desde F32 (340,4 MB) hasta Q2_0-pure (25,7 MB). El modelo base es un transformer de arquitectura Llama con una ventana de contexto de 1024 tokens y soporte para ruso e inglés.

Su relevancia es limitada pero concreta: se trata de un modelo extremadamente pequeño (0,976 mil millones de tokens de preentrenamiento) entrenado principalmente para aprender personalidad y formato de chat, no para resolver tareas de conocimiento. El propio autor documenta que los benchmarks están cerca del nivel aleatorio (HellaSwag 33,80 frente a 25,00 aleatorio, GSM8K 2,50, HumanEval 0,00). Su interés está en la ingeniería de cuantización: al tener dimensiones ocultas de 640 y 1856, no divisibles por 256, el repositorio evita los formatos K-quant y documenta por qué.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer) |
| Parametros totales | 84,6 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | F32, F16, BF16, Q8_0, Q5_1, Q5_0, Q5_0-pure, Q4_1, Q4_1-pure, Q4_0, Q4_0-pure, IQ4_NL, IQ4_NL-pure, Q2_0, Q2_0-pure |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama con dimensiones ocultas de 640 y 1856, lo que condiciona todo el proceso de cuantizacion: los formatos K-quant, IQ2, IQ3, IQ4_XS y TQ2_0 de llama.cpp requieren bloques de 256 pesos, y al no ser divisibles esas dimensiones, llama.cpp sustituye silenciosamente unos formatos por otros. Por ese motivo el repositorio solo incluye formatos compatibles de forma nativa con bloques de 32 (Q8_0, Q5_1, Q5_0, Q4_1, Q4_0, IQ4_NL), bloques de 64 (Q2_0) y sin cuantizar (F32, F16, BF16). Los archivos IQ4_NL y Q2_0 se generaron con imatrix, calibrada sobre documentos en ruso y Python (64 chunks).

El preentrenamiento empleó 0,976 mil millones de tokens. La model card del repositorio base (lugar donde se describe el proceso de entrenamiento) no detalla la composición del dataset ni si hubo RLHF o DPO; en esta ficha esos datos figuran como no disponibles. El autor indica que la identidad del modelo (nombre y creador) está efectivamente aprendida, y que el resto de capacidades de conocimiento, matemáticas y código son débiles por escala de datos y parámetros.

## Capacidades

- Generación de texto y conversación multi-turno en ruso e inglés.
- Aprendizaje de identidad: responde correctamente sobre su nombre (Robik-1-Flash-Lite-Test) y su creador (RobTeam).
- Plantilla de chat embebida en el GGUF, activable con el flag `--jinja` en llama.cpp.
- Compatibilidad con endpoints tipo OpenAI mediante `llama-server` (tag `endpoints_compatible`).
- Razonamiento, matemáticas y generación de código muy limitados: GSM8K 2,50 y HumanEval 0,00 en float32.
- Tool calling, function calling, razonamiento multi-paso y modo de pensamiento: no disponibles en la información proporcionada.

## Casos de uso

- Demostración de cuantizaciones GGUF: el repositorio sirve como caso práctico para comparar formatos (PPL y velocidad de cada archivo) en modelos con dimensiones no alineadas a bloques de 256.
- Pruebas de integración con llama.cpp, Ollama y LM Studio: ideal para validar pipelines de despliegue con un modelo de menos de 100 MB y carga instantánea.
- Evaluación de latencia en CPU: con 4 núcleos (Ryzen 7 3800X) el Q4_0-pure alcanza 459 tok/s en generación (tg128), útil para calibrar infraestructura de bajo coste.
- Chat con personalidad fija en entornos educativos o de prueba: mantiene conversación e identidad aprendida con 1024 tokens de contexto.
- Pruebas de plantilla Jinja y compatibilidad de API OpenAI: verificar el flag `--jinja` y la exposición con `llama-server` en prototipos.
- Investigación sobre degradación por cuantización extrema: los archivos Q2_0 y Q2_0-pure muestran PPL de 5666,76 y 18667,77 frente a 13,31 de F32, un dato útil para estudiar el umbral de colapso.

## Benchmarks y rendimiento

Resultados del modelo base medidos en float32 (20 benchmarks publicados en el repositorio principal; aquí solo los resumidos por el autor):

| Benchmark | Resultado | Referencia aleatoria |
|---|---|---|
| HellaSwag | 33,80 | 25,00 |
| GSM8K | 2,50 | - |
| HumanEval | 0,00 | - |

Comparativa de cuantizaciones (PPL, velocidad en CPU con 4 núcleos, selección):

| Formato | Tamano (MB) | Bits/peso | PPL | pp512 (tok/s) | tg128 (tok/s) |
|---|---:|---:|---:|---:|---:|
| F32 | 340,4 | 32,18 | 13,31 | 884 | 127 |
| F16 | 171,2 | 16,18 | 13,31 | 899 | 217 |
| BF16 | 171,2 | 16,18 | 13,31 | 654 | 202 |
| Q8_0 | 91,9 | 8,68 | 13,32 | 825 | 316 |
| Q5_1 | 72,0 | 6,80 | 13,37 | 558 | 267 |
| Q5_0 | 68,0 | 6,42 | 13,36 | 654 | 274 |
| Q5_0-pure | 60,1 | 5,68 | 13,41 | 639 | 279 |
| Q4_1 | 64,0 | 6,05 | 13,63 | 630 | 296 |
| Q4_1-pure | 54,8 | 5,18 | 13,77 | 652 | 312 |
| Q4_0 | 60,0 | 5,67 | 13,64 | 1233 | 400 |
| Q4_0-pure | 49,5 | 4,68 | 13,69 | 1162 | 459 |
| IQ4_NL | 60,2 | 5,69 | 13,59 | 1242 | 396 |
| IQ4_NL-pure | 49,5 | 4,68 | 13,70 | 1267 | 448 |
| Q2_0 | 42,1 | 3,98 | 5666,76 | 689 | 332 |
| Q2_0-pure | 25,7 | 2,43 | 18667,77 | 687 | 346 |

## Requisitos de hardware

- VRAM en GPU: inferior a 1 GB para todos los formatos (el archivo mayor, F32, ocupa 340,4 MB); cifra exacta de VRAM no disponible.
- Cabe en cualquier GPU de consumo, incluidas tarjetas con menos de 1 GB de memoria o GPU integradas; también se ejecuta íntegramente en CPU.
- Despliegue soportado: llama-cli, llama-server, llama-bench (llama.cpp versión b13683 o superior), Ollama y LM Studio.
- Rendimiento medido en CPU AMD Ryzen 7 3800X con 4 núcleos (KVM): 459 tok/s de generación con Q4_0-pure y 127 tok/s con F32; prefill de 512 tokens entre 558 y 1267 tok/s según el formato.
- No hay datos de rendimiento en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia |
|---|---:|---:|---|---|
| Robik-1-Flash-Lite-Test-GGUF | 84,6 M | 1024 | HellaSwag 33,80; GSM8K 2,50; HumanEval 0,00 | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de modelos comparables en la información proporcionada; el tamaño (84,6 M) y los resultados casi aleatorios lo sitúan en una categoría de experimento de entrenamiento más que de modelo de producción.

## Limitaciones y advertencias

- Conocimiento, matemáticas y código muy limitados: 84,6 millones de parámetros y 0,976 mil millones de tokens de preentrenamiento.
- Contexto de solo 1024 tokens, insuficiente para documentos largos o conversaciones extensas.
- Los archivos Q2_0 y Q2_0-pure son inutilizables en uso real (PPL 5666,76 y 18667,77).
- Sin ajuste de seguridad: no hay alineación ni filtros de contenido documentados.
- Licencia no disponible: no se puede verificar si se permite uso comercial; conviene consultar el repositorio principal antes de desplegar.
- Idiomas: solo ruso e inglés; el comportamiento en español no está garantizado.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación alto por la escala del entrenamiento; no usar como fuente de datos.
- Repositorio sin descargas ni likes en el momento de la consulta, sin validación por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/RobTeam/Robik-1-Flash-Lite-Test-GGUF
- Repositorio principal del modelo: https://huggingface.co/RobTeam/Robik-1-Flash-Lite-Test
- Notebook de entrenamiento: https://www.kaggle.com/code/rubinakis/robik-1-flash-lite-test-85m-training

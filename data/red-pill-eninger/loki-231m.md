# red-pill-eninger/Loki-231M

## Resumen

Loki-231M es un modelo de lenguaje base de 230.727.680 parametros entrenado desde cero por un unico desarrollador (red-pill-eninger) como proyecto personal en dos GPU AMD de consumo (RX 9070 XT de 16 GB), con un entrenador propio escrito en PyTorch y Triton. Emplea una arquitectura transformer tipo Llama y se publica con la libreria transformers, pesos en safetensors y licencia MIT.

El modelo se entrena sobre aproximadamente 4.600 millones de tokens del dataset m-a-p/FineFineWeb-sample, en un total de 47 horas de GPU. No es un modelo conversacional: es un modelo base que continua texto, sin ajuste por instrucciones ni por preferencias, y con una ventana de contexto de 1.024 tokens. Su interes es principalmente metodologico y educativo: demuestra que es posible entrenar un LM de 231M en hardware de consumo AMD con kernels Triton propios y el optimizador Muon.

Su relevancia actual es acotada pero clara: sirve como referencia reproducible para entrenamiento casero, para experimentos de scaling a baja escala y para evaluar tecnicas de entrenamiento en ROCm. Las metricas publicadas (perplejidad 23,72; MMLU 25,12%) confirman que el modelo tiene una gramatica razonable pero casi ningun conocimiento factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (d_model 1024, L=16 segun el identificador del checkpoint) |
| Parametros totales | 230.727.680 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; el autor indica que corre en CPU) |
| Idiomas soportados | ingles |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer decoder-only de estilo Llama, con nombres de tensores compatibles con la implementacion de Llama en transformers. Segun el identificador del checkpoint (d1024_L16_muon), usa una dimension de modelo de 1.024 y 16 capas. El entrenamiento se realizo con un entrenador propio en PyTorch y Triton, tres kernels Triton escritos a mano, DDP y el optimizador Muon. El autor indica que la arquitectura se eligio tras sondear el throughput de 12 candidatos.

Los datos de entrenamiento provienen de m-a-p/FineFineWeb-sample, con un total de 4.600 millones de tokens vistos a lo largo de 47 horas de GPU en dos RX 9070 XT de 16 GB, con una MFU estable en torno al 42%. No se aplico RLHF, DPO, SFT ni plantilla de chat. El modelo se entreno con el token de inicio de secuencia `<|bos|>` (id 49152) obligatorio en la posicion 0 de cada secuencia: `AutoTokenizer` no lo anade por defecto, y omitirlo degrada la perplejidad de 3,17 a entre 5,9 y 6,1 nats. El tokenizador incluye tambien `<|eos|>`, `<|pad|>`, `<|unk|>`, `<|system|>`, `<|user|>` y `<|assistant|>`, pero solo `<|bos|>` tiene uso real.

## Capacidades

- Generacion y continuacion de texto en ingles a partir de un prefijo, con decodificacion avara como opcion mas legible para este tamano.
- Modelado de gramatica inglesa: BLiMP (67 subtareas) alcanza el 79,67%, proximo a modelos mucho mayores.
- Razonamiento y sentido comun muy limitados: MMLU 25,12%, ARC-challenge 23,89%, WinoGrande 51,38%.
- Codigo escaso y defectuoso: 2,02 bits por byte en Python frente a 0,98 en paginas web.
- Sin soporte de tool calling ni de function calling.
- Sin soporte de agentes ni de razonamiento multi-paso entrenado.
- Sin modo conversacional: no se entreno con plantilla de chat, por lo que no existe modo de sistema, instrucciones ni alineacion de seguridad.
- Monolingue en ingles.
- Ventana de contexto maxima de 1.024 tokens entrenados; mas alla es distribucion fuera de entrenamiento.

## Casos de uso

- Experimentos de scaling a baja escala: sirve como punto de control reproducible para estudiar curvas de perdida desde 5,1 hasta 3,17 nats a lo largo de 4,6B de tokens, comparando metodologias de optimizacion.
- Validacion de herramientas de entrenamiento en ROCm: el autor publica el entrenador, los kernels Triton y el sistema DDP, por lo que el checkpoint sirve para verificar pipelines de entrenamiento en GPU AMD de consumo.
- Generacion de texto de relleno y pruebas de infraestructura: con 461 MB de pesos en bfloat16, cabe en cualquier GPU o incluso en CPU, lo que lo hace util para probar servidores de inferencia y tuberias de despliegue antes de usar modelos mayores.
- Investigacion sobre sensibilidad a tokens especiales: el efecto del `<|bos|>` obligatorio (2,9 nats de perplejidad) lo convierte en un caso de estudio para analizar el impacto de la preparacion de datos y del tokenizador.
- Evaluacion de metricas de bajo recurso: al publicar el script propio de evaluacion y los resultados de 13 tareas, permite reproducir comparativas con gpt2-124M, SmolLM2-135M y LFM2.5-350M-Base bajo las mismas condiciones.
- Estudio de modelos de adquisicion del lenguaje: pese a que la prueba BabyLM no resulta informativa aqui (2,041 meses de MAD frente a una linea base de 2,056), el checkpoint es un candidato para comparar con modelos entrenados sobre corpus infantiles.
- Demostracion de decodificacion: es adecuado para practicas de decodificacion avara frente a muestreo, ya que con decodificacion avara la salida es mas coherente y se observan bucles con facilidad.

## Benchmarks y rendimiento

Todos los resultados provienen del programa de evaluacion propio del autor, no de `lm-eval`, con el tokenizador de cada modelo y un limite de 1.024 tokens. Las diferencias pequenas entre modelos publicadas por terceros no son comparables directamente.

| Prueba | Loki-231M | gpt2-124M | SmolLM2-135M | LFM2.5-350M-Base |
|---|---|---|---|---|
| Entropia cruzada retenida (8,0M tokens web) | 3,1663 nats/token | no disponible | no disponible | no disponible |
| Perplejidad | 23,72 | no disponible | no disponible | no disponible |
| Bits por byte (mismo texto) | 0,9764 (0,9889 en la tabla comparativa) | 1,0782 | 0,9750 | 0,9669 |
| LAMBADA | 25,13% | 32,3% | 43,8% | 35,9% |
| HellaSwag (10-shot, normalizado por longitud) | 33,31% | 31,0% | 44,1% | 47,1% |
| PIQA (normalizado) | 64,64% | no disponible | no disponible | no disponible |
| ARC-easy (normalizado) | 41,62% | 40,1% | 57,5% | 68,7% |
| ARC-challenge (normalizado) | 23,89% | no disponible | no disponible | no disponible |
| BoolQ (normalizado) | 61,65% | no disponible | no disponible | no disponible |
| WinoGrande | 51,38% | no disponible | no disponible | no disponible |
| MMLU (5-shot) | 25,12% | no disponible | no disponible | no disponible |
| BLiMP (67 subtareas, gramatica) | 79,67% | 82,37% | 80,26% | 79,44% |
| EWoK (conocimiento basico del mundo) | 53,08% | 54,11% | 57,53% | 56,55% |
| StoryCloze | 58,3% | no disponible | no disponible | no disponible |
| Tokens de entrenamiento | 4,6B | ~40B | 2T | 28T |

## Requisitos de hardware

- Inferencia con pesos en bfloat16: el fichero de pesos ocupa 461 MB; la VRAM necesaria para cargar el modelo, el tokenizador y la cache KV para 1.024 tokens es inferior a 1 GB.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM es suficiente; no hay requisitos especificos publicados.
- Cabe en GPU de consumo de gama baja e incluso en CPU, aunque de forma lenta, segun el autor.
- Entrenamiento de referencia: dos AMD RX 9070 XT de 16 GB con ROCm y kernels Triton, 47 horas de GPU para 4,6B de tokens con un 42% de MFU.
- Opciones de despliegue: la model card usa transformers con `AutoModelForCausalLM`; el repositorio incluye la etiqueta `text-generation-inference` y `endpoints_compatible`. No se publican instrucciones ni pesos en GGUF, vLLM u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Tokens de entrenamiento | Disponibilidad |
|---|---|---|---|---|---|
| Loki-231M | 230,7M | 1.024 | MIT | 4,6B | Hugging Face, con codigo de entrenamiento en GitHub |
| gpt2-124M | 124M | 1.024 | MIT | ~40B | Hugging Face |
| SmolLM2-135M | 135M | no disponible en la informacion | no disponible en la informacion | 2T | Hugging Face |
| LFM2.5-350M-Base | 350M | no disponible en la informacion | no disponible en la informacion | 28T | Hugging Face |

En las tareas que requieren conocimiento factual (MMLU, EWoK, ARC-challenge, WinoGrande), Loki-231M se situa cerca del azar, coherente con su escaso volumen de datos. En gramatica (BLiMP 79,67%) esta al nivel de SmolLM2-135M (80,26%) y LFM2.5-350M-Base (79,44%), lo que sugiere que la arquitectura y el tokenizador capturan bien la sintaxis del ingles con muy pocos datos. La principal ventaja de Loki-231M es su caracter reproducible: licencia MIT, entrenador y kernels abiertos, y un coste de entrenamiento documentado de 47 horas de GPU.

## Limitaciones y advertencias

- No esta ajustado por instrucciones: ante una pregunta, continua el texto en lugar de responder. No existe modo de chat, prompt de sistema ni entrenamiento de seguridad.
- Conocimiento factual practicamente nulo: EWoK 53,08% frente a un 50% de azar; MMLU 25,12%. No sabe de forma fiable hechos basicos del mundo.
- Codigo deficiente: 2,02 bits por byte en Python frente a 0,98 en texto web; no es apto para generacion de codigo en produccion.
- Bucles en decodificacion avara: el propio autor muestra repeticiones tras unas pocas palabras en la salida de ejemplo; recomienda generaciones cortas.
- Contexto de 1.024 tokens: continuar mas alla produce distribucion fuera de entrenamiento.
- Requiere `<|bos|>` en la posicion 0: con `AutoTokenizer` hay que anadirlo manualmente; omitirlo degrada la perplejidad de 3,17 a 5,9-6,1 nats y produce salidas incoherentes.
- `apply_chat_template` no convierte el modelo en conversacional, pese a que el tokenizador tenga tokens de sistema, usuario y asistente.
- Solo ingles; el corpus es un unico conjunto web de 5,29B de tokens (el texto de la model card se corta en ese punto).
- Sesgos: no se han publicado analisis de sesgos, toxicidad ni evaluaciones de seguridad; al completar texto sin filtros replicara los sesgos del corpus web.
- Riesgo de alucinacion alto en cualquier afirmacion factual, dado que el conocimiento es practicamente inexistente.
- Licencia MIT: permite uso comercial sin restricciones, pero la ausencia de alineacion y de filtros hace desaconsejado su uso en productos dirigidos al publico.
- Las metricas comparativas provienen de un script propio distinto de `lm-eval`, por lo que no son directamente comparables con tablas de benchmark publicadas por terceros.
- La prueba BabyLM resulto no informativa (2,041 meses de MAD frente a una linea base sin modelo de 2,056).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/red-pill-eninger/Loki-231M
- Repositorio del entrenador y evaluaciones: https://github.com/red-pill-eninger/Train-a-231M-parameter-LM-in-23.6-hours-on-2-consumer-AMD-GPUs
- Dataset de entrenamiento: https://huggingface.co/datasets/m-a-p/FineFineWeb-sample

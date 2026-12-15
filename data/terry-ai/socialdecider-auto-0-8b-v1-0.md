# terry-ai/SocialDecider-Auto-0.8B-v1.0

## Resumen

SocialDecider-Auto-0.8B-v1.0 es un modelo de clasificación de texto y toma de decisiones condicionada por política, desarrollado por terry-ai. Se construye como un ajuste fino (*finetune*) del backbone Qwen/Qwen3.5-0.8B, con una cabeza de decisión entrenada en FP32 que añade parámetros al modelo base (el recuento total de pesos en el Hub es de 873.438.784). Su propósito es recibir texto, instrucciones y criterios de decisión definidos por el usuario, y devolver decisiones categóricas (`choice`), juicios booleanos (`noul`) y puntuaciones ordenadas (`score`) junto con distribuciones de probabilidad.

El modelo está orientado al dominio automovilístico en chino, cubriendo tareas como relevancia, sentimiento hacia un objetivo, categorización de contenido y selección de vehículos. También se ha evaluado sobre traducciones emparejadas al inglés de publicaciones sociales chinas, aunque la calidad nativa en inglés o en otros dominios no está establecida. Se distribuye como un artefacto autónomo con backbone fusionado en BF16, tokenizador exacto y calibración por tipo de decisión.

Su relevancia actual radica en que ofrece una alternativa pequeña (clase 0.8B) y de pesos abiertos para decisiones estructuradas en producción, ejecutable en el motor de *pooling* nativo de vLLM mediante el endpoint `/v1/systemone`. No es un modelo de chat: requiere vLLM 0.34.0 con un *overlay* de compatibilidad incluido, y el vLLM estándar sin parchear no está cualificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-0.8B) con cabeza de decisión conjunta entrenada en FP32 |
| Parametros totales | 873.438.784 (backbone 0.8B más parámetros de la cabeza de decisión) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens para evidencia de entrenamiento/calidad; 16.384 tokens de capacidad de servicio (solo probado) |
| Tipos de cuantizacion | No disponible (el artefacto se distribuye en BF16; no se documentan cuantizaciones) |
| Idiomas soportados | Chino (`zh`) e inglés (`en`) |
| Licencia | Apache-2.0 (los componentes del runtime tienen licencias distintas) |
| Formato de pesos | Safetensors (artefacto fusionado en BF16; repo de 1.9 GB) |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen/Qwen3.5-0.8B y le añade una cabeza de decisión conjunta entrenada en FP32, con calibración específica por tipo de decisión. El artefacto final es un backbone fusionado en BF16 acompañado del tokenizador exacto. El checkpoint seleccionado es el 4000 (según `export_provenance.json`). La model card describe un recetario de entrenamiento y reparación de *workflow*, aunque no detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas como RLHF o DPO.

El modelo se ejecuta en el motor de *pooling* nativo de vLLM (no en modo *chat completion*) y expone el endpoint `/v1/systemone`. No requiere un servidor de inferencia separado ni un proceso externo para la cabeza de decisión. La integración se validó sobre hardware NVIDIA A800 y exige vLLM 0.34.0 más el *overlay* de compatibilidad incluido; el instalador verifica los hashes del código upstream y del *overlay* y crea una copia aislada del paquete. No es necesario `trust_remote_code` ni descargar por separado el modelo base.

## Capacidades

- Clasificación de texto y toma de decisiones condicionada por política: devuelve `choice` (categórica), `noul` (booleana) y `score` (ordenada) con distribuciones de probabilidad.
- Acepta texto o estado JSON junto con preguntas y criterios definidos por el usuario.
- Decisiones de dominio automovilístico en chino: relevancia, sentimiento hacia un objetivo, categorización de contenido y selección de vehículos.
- Evaluación sobre traducciones emparejadas al inglés de publicaciones sociales chinas.
- Calibración por tipo de decisión incluida en el artefacto.
- Solo texto: la inferencia de imagen, audio y vídeo no está cualificada (el ejemplo de servicio limita `image` y `video` a 0).
- No es un modelo de chat ni de generación libre; no se documenta soporte de *tool calling*, agentes o modo de razonamiento extendido.

## Casos de uso

- Moderación y clasificación de publicaciones sociales automovilísticas: el modelo recibe el texto de un post y criterios definidos por el usuario y devuelve una categoría (`choice`) y una puntuación (`score`) con distribución de probabilidad, útil para enrutar contenido en un pipeline de moderación.
- Análisis de sentimiento hacia una marca o vehículo concreto: mediante juicios booleanos (`noul`) y puntuaciones ordenadas, permite medir la actitud del texto hacia un objetivo especificado en los criterios.
- Selección de vehículos en asistentes de compra: dado un texto de consulta y un conjunto de criterios, el modelo devuelve la opción categórica correspondiente y su probabilidad, integrable en un flujo de recomendación.
- Enrutamiento de consultas en atención al cliente del sector automoción: con los 8.192 tokens de contexto de calidad, puede clasificar conversaciones o mensajes largos en categorías de intención definidas por política.
- Evaluación de relevancia en corpus de contenido: el modelo puntúa si un texto es relevante para un tema o consulta dados, lo que permite filtrar y ordenar resultados en pipelines de datos.
- Clasificación multilingüe zh/en en publicaciones sociales: para corpus con posts chinos y sus traducciones al inglés emparejadas, aplica los mismos criterios y devuelve decisiones comparables entre ambos idiomas.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Precisión en benchmark chino (1.817 decisiones) | 90,26% |
| Precisión en benchmark inglés (1.817 decisiones emparejadas) | 84,31% |
| Precisión combinada (3.634 decisiones específicas de idioma) | 87,29% |

Las puntuaciones miden el acuerdo con referencias adjudicadas por IA; el conjunto inglés incluye traducciones marcadas para revisión. No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 1,9 GB en BF16 y el ejemplo de servicio reserva 2.147.483.648 bytes (2 GiB) de caché KV, además de los pesos y el runtime.
- GPU recomendadas: la integración se validó en NVIDIA A800; no se documentan otras GPU cualificadas.
- GPU de consumo: no disponible; no se confirma compatibilidad con GPU de consumo.
- Opciones de despliegue: vLLM 0.34.0 con el *overlay* de compatibilidad incluido, usando `--runner pooling` y el endpoint `/v1/systemone`. No se documentan llama.cpp, Ollama, TGI ni otras opciones.
- Latencia y throughput: no disponibles. El ejemplo de servicio usa `--max-num-seqs 1`, `--max-num-batched-tokens 32768` y `--enforce-eager`, sin datos de rendimiento publicados.
- Entorno: Python 3.12, GPU/driver NVIDIA compatibles y compilador C/C++; el paquete no incluye binarios de GPU ni bibliotecas de compatibilidad de driver.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SocialDecider-Auto-0.8B-v1.0 | 873.438.784 | 8K calidad / 16K servicio | 90,26% zh; 84,31% en; 87,29% combinado | Apache-2.0 | Hugging Face, requiere vLLM 0.34.0 + overlay |
| Qwen/Qwen3.5-0.8B (modelo base) | ~0.8B | No disponible en la información | No disponible en la información | No disponible en la información | Hugging Face |
| SocialDecider-Auto-4B-v1.0 (misma familia) | No disponible en la información | No disponible en la información | No disponible en la información | No disponible en la información | Hugging Face (colección SocialDecider-Auto v1.0) |

La model card menciona que el *playground* permite comparar tres modelos de la familia, pero no se detallan en la información disponible los datos de las otras variantes.

## Limitaciones y advertencias

- Solo está cualificado para texto en chino y para traducciones emparejadas al inglés; la calidad nativa en inglés o en otros dominios no está establecida.
- Las puntuaciones de benchmark miden acuerdo con referencias adjudicadas por IA y el conjunto inglés contiene traducciones marcadas para revisión, lo que limita la interpretación de los resultados.
- No es un modelo de chat ni de generación libre: requiere el endpoint `/v1/systemone` y el motor de *pooling* de vLLM.
- Dependencia estricta de vLLM 0.34.0 más el *overlay* incluido; el vLLM estándar sin parchear no está cualificado y no se garantiza compatibilidad con otras versiones.
- Los componentes del runtime tienen licencias distintas de la Apache-2.0 de los pesos.
- La inferencia de imagen, audio y vídeo no está cualificada.
- El contexto de calidad es de 8.192 tokens; los 16.384 tokens solo se han probado como capacidad de servicio.
- El servidor escucha en local por defecto; para despliegue en red hay que configurar autenticación y control de acceso.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un modelo de decisión, los errores se manifiestan como clasificaciones incorrectas con su probabilidad asociada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/terry-ai/SocialDecider-Auto-0.8B-v1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Colección SocialDecider-Auto v1.0: https://huggingface.co/collections/terry-ai/socialdecider-auto-v10-6b0ec9ca770e58a601f7eba9
- Playground (Space): https://huggingface.co/spaces/terry-ai/SocialDecider-Auto-Playground
- Conjunto de test en inglés: https://huggingface.co/datasets/terry-ai/SocialDecider-Auto-Holdout-EN-v1.0
- Repositorio de uso, servicio y scripts de benchmark: https://github.com/terry-code-lab/SocialDecider-Auto
- Detalles de benchmark: https://github.com/terry-code-lab/SocialDecider-Auto/blob/main/docs/benchmark.md
- Informe técnico (PDF): https://huggingface.co/terry-ai/SocialDecider-Auto-4B-v1.0/resolve/main/docs/SocialDecider-Auto-Technical-Report-v1.0.pdf

# Trytellypls/telly-oasis-1

## Resumen

Telly Oasis 1 es un transformer decoder-only de estilo GPT-2, construido desde cero en PyTorch por el autor Trytellypls (TellyAI) y publicado en Hugging Face. Se trata de un modelo de juguete o experimental, no de un modelo de produccion: cuenta con tan solo 3.300.096 parametros, 4 bloques transformer, 4 cabezas de atencion, dimension oculta 256 y una ventana de contexto de 512 tokens. Emplea un tokenizador a nivel de caracter con un vocabulario de 4481 caracteres.

El modelo se entreno en Google Colab sobre una GPU Tesla T4 a partir de un checkpoint previo (TellyAI-Telly-Oasis-1-Pre1r, epoca 2, train_loss 2.0096), continuando el entrenamiento sobre el dataset trytellypls/telly-oasis-1, compuesto por aproximadamente 2,5 millones de conversaciones. La innovacion principal de esta version es la ampliacion del vocabulario de 53 a 4481 caracteres, corrigiendo la ausencia de digitos, letras y signos de puntuacion que provocaba que la mayor parte del texto real se mapeara a `<unk>`.

Su relevancia es fundamentalmente didactica: sirve como ejemplo reproducible de pipeline completo de entrenamiento (tokenizacion a nivel de caracter, formato de prompt con etiquetas system/human/gpt, checkpoint con estado del optimizador) para quienes quieran entender el ciclo de vida de un modelo de lenguaje desde cero. No es adecuado para tareas de produccion ni para usos que requieran calidad linguistica real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2, 4 bloques, 4 cabezas, hidden 256, embeddings atados (tied embeddings) |
| Parametros totales | 3.300.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch `.pt` sin cuantizacion publicada) |
| Idiomas soportados | no disponible (tokenizador a nivel de caracter; sin evaluacion multilingue) |
| Licencia | MIT (heredada de TellyAI, segun la model card) |
| Formato de pesos | PyTorch `.pt` (checkpoints/telly_oasis_1.pt y checkpoints/best_model.pt) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo GPT-2 con 4 bloques, 4 cabezas de atencion, dimension oculta de 256 y embeddings atados entre la capa de entrada y la de salida. Usa un tokenizador a nivel de caracter (models/tokenizer_vocab.json) con un vocabulario ampliado a 4481 caracteres, frente a los 53 del checkpoint previo. El entrenamiento es de prediccion del siguiente token sobre conversaciones en formato `<system>...</system> <human>...</human> <gpt>...`.

El entrenamiento se ejecuto en una Tesla T4 con 2 epocas de 3000 pasos cada una (6000 pasos en total), batch de 32, learning rate 0,0003 con warmup de 200 pasos y AdamW con betas (0,9; 0,95). La loss de entrenamiento partio de aproximadamente 1,8015 y termino en 1,4588, con una mejor validacion de 1,3635. Se filtraron las conversaciones para requerir que contuvieran y terminaran con una respuesta del asistente (REQUIRE_GPT=True). No se documentan tecnicas de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Generacion de texto a nivel de caracter en el formato de prompt entrenado (`<system>`, `<human>`, `<gpt>`).
- Continuacion de conversaciones cortas dentro de la ventana de 512 tokens.
- No hay evidencia documentada de razonamiento, codigo, matematicas ni vision.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas; el tokenizador a nivel de caracter no garantiza cobertura linguistica real.
- Capacidad especial: ninguna documentada (sin modo thinking, sin vision, sin audio).

## Casos de uso

- Docencia y aprendizaje: util como ejemplo minimo y reproducible de un transformer decoder-only completo, con codigo de entrenamiento, tokenizador y checkpoint incluidos, para explicar tokenizacion a nivel de caracter y formato de prompt.
- Experimentacion con tokenizadores: permite estudiar el impacto de ampliar el vocabulario de 53 a 4481 caracteres y como afecta a la tasa de `<unk>` y a la loss.
- Pruebas de pipeline de entrenamiento en Colab: sirve para validar flujos de entrenamiento en GPU consumer (T4) con checkpoints que incluyen estado del optimizador.
- Generacion de texto de demostracion: para mostrar en charlas o tutoriales como un modelo diminuto produce texto incoherente pero estructuralmente valido segun el formato de prompt.
- Reproduccion de experimentos: el log de loss, la curva y el informe de estado permiten replicar y comparar configuraciones de hiperparametros.
- Base para ablaciones academicas: punto de partida para estudiar tecnicas de regularizacion, warmup o filtrado de datos en modelos de muy bajo parametraje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de entrenamiento: train_loss inicial ~1,8015, final ~1,4588 y mejor validacion 1,3635.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB (3,3 M de parametros en precision completa; el repositorio ocupa 0,3 GB incluyendo estado del optimizador).
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1060, RTX 2060, RTX 3060, RTX 4090) es mas que suficiente; el entrenamiento se realizo en una Tesla T4.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM, e incluso en CPU para inferencia interactiva.
- Opciones de despliegue: PyTorch nativo con el script `chat.py` incluido en el repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (los pesos son `.pt`, no safetensors ni GGUF).
- Latencia y throughput: no disponibles; por el tamano del modelo se espera latencia de milisegundos en GPU y de decenas de milisegundos por token en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Telly Oasis 1 | 3,3 M | 512 | MIT | Hugging Face (repo propio) |
| GPT-2 small (OpenAI) | 124 M | 1024 | MIT | Hugging Face |
| TinyStories-1M (Ronak) | ~1 M | 512 | MIT | Hugging Face |
| nanoGPT (Karpathy) | configurable (~10-124 M) | configurable | MIT | GitHub |

La comparativa se basa en la categoria de modelos diminutos de codigo abierto; no se dispone de datos de rendimiento comparables para Telly Oasis 1.

## Limitaciones y advertencias

- Calidad linguistica muy limitada: con 3,3 M de parametros y tokenizacion a nivel de caracter, el texto generado sera en gran medida incoherente y no apto para uso real.
- Riesgo alto de alucinacion y de respuestas sin sentido; no debe usarse en produccion ni en atencion al cliente.
- Ventana de contexto muy corta (512 tokens), insuficiente para documentos o conversaciones largas.
- Cobertura idiomatica no documentada; el vocabulario a nivel de caracter no garantiza un comportamiento multilingue correcto.
- Licencia MIT declarada en la model card, pero el campo de licencia del repositorio en Hugging Face figura como no disponible; conviene verificar antes de un uso comercial.
- Sin evaluacion de sesgos ni de seguridad; no se han publicado analisis de toxicidad ni de robustez.
- El checkpoint incluye estado del optimizador, lo que aumenta el tamano del archivo y requiere cargarlo con el esquema de `train.py`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Trytellypls/telly-oasis-1
- Canal del autor: https://www.youtube.com/@trytellypls

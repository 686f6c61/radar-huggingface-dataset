# yanpeng051821/siglip-lfm2.5-color-projector

## Resumen

`yanpeng051821/siglip-lfm2.5-color-projector` es un experimento controlado de alineación de características, no un modelo de visión-lenguaje (VLM) autónomo. Lo publica el usuario `yanpeng051821` y consiste en un único componente entrenado: un proyector lineal (afín) de 768 a 2.048 dimensiones con 1.574.912 parámetros que inserta 196 vectores de parche de `google/siglip-base-patch16-224` en el turno de usuario de `LiquidAI/LFM2.5-1.2B-Instruct`, ambos congelados.

El problema que aborda es si un proyector lineal puede enseñar a un modelo de lenguaje congelado a usar información de color procedente de una imagen. El modelo genera una palabra de color y un token de parada, sin opciones de respuesta. Se entrenó con pares sintéticos y con datos de VQAv2 filtrados y reformateados del conjunto `yanpeng051821/paired-color-qa`.

Su relevancia es metodológica: sirve como referencia reproducible para estudiar alineación de características y para comparar ramas de entrenamiento (sintética frente a datos reales) con un protocolo y unas predicciones guardadas. No debe emplearse como sistema general de VQA, OCR ni medición de color.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyector lineal afín (768 a 2.048) sobre SigLIP base patch16-224 y LFM2.5-1.2B-Instruct congelados; 196 vectores de parche insertados en el turno de usuario |
| Parametros totales | 1.574.912 parámetros entrenables en el proyector; los backbones no se incluyen en el repositorio |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; la referencia usa BF16 en CUDA y FP32 en CPU |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Código Python original bajo Apache 2.0; los pesos del proyector se publican para reproducibilidad sin licencia de redistribución ni comercial separada; backbones sujetos a sus licencias (SigLIP y licencia LFM de origen) |
| Formato de pesos | Checkpoints de PyTorch (no disponible el detalle de ficheros; no debe cargarse como modelo de Transformers ni como adaptador PEFT) |

## Arquitectura y entrenamiento

La arquitectura es un emparejamiento de dos modelos congelados más un proyector afín entrenable. El codificador visual `google/siglip-base-patch16-224` produce 196 vectores de parche de 768 dimensiones; el proyector los lleva a 2.048 dimensiones y los inserta en el turno de usuario de `LiquidAI/LFM2.5-1.2B-Instruct`, que genera una palabra de color y un token de parada. No hay elección múltiple ni cabeza de clasificación adicional.

El entrenamiento se organiza en dos checkpoints publicados. `B1-e1` se obtiene con 72 actualizaciones sobre formas sintéticas y alcanza 48/48 en pares sintéticos, 148/206 en fotos reales y 50/103 en pares reales. `B2-e2` (por defecto) añade 80 actualizaciones sobre VQAv2 y alcanza 48/48 en sintéticos, 165/206 en fotos reales y 64/103 en pares reales. Un par se considera correcto solo si ambas imágenes producen el identificador de color exacto en minúsculas y el token final. Con 120 pasos extra iguales, la rama de datos reales superó 63 pares frente a 56 de la rama sintética continuada. Los resultados corresponden a un único seed y a dos clases de respuesta, sobre subconjuntos locales de retención, no a puntuaciones oficiales de VQAv2.

## Capacidades

- Respuesta a preguntas de color sobre una imagen: devuelve una palabra de color en minúsculas y un token de parada, por ejemplo `{"answer": "red", "ids": [1597, 7], "stopped": true}`.
- Procesamiento visual mediante 196 vectores de parche de SigLIP proyectados al espacio del modelo de lenguaje.
- Ejecución en modo pregunta-respuesta de un solo turno con pregunta opcional (`--question "What color is the car?"`).
- Reproducción local de predicciones y recuento de aciertos sin GPU ni descarga del conjunto de datos (`review.py`).
- No soporta tool calling, agentes, razonamiento multi-paso ni otras capacidades multimodales más allá del color.
- Solo inglés.

## Casos de uso

- Estudio de alineación de características: permite medir cuánta información de color puede extraerse de un codificador visual congelado mediante un proyector lineal de 1,57 M de parámetros, usando el protocolo y las predicciones publicadas.
- Reproducción de experimentos: los scripts `training/run_alignment_colors.py` y `training/audit_alignment_colors.py` permiten repetir las ramas B0/B1/B2 y el control emparejado con las revisiones fijadas de los backbones.
- Comparación de estrategias de datos: la diferencia entre 63 y 56 pares a favor de datos reales frente a sintéticos sirve como caso de estudio de transferencia dominio sintético a real.
- Docencia y divulgación: ejemplo mínimo y verificable de cómo se conecta un codificador visual con un modelo de lenguaje sin entrenar los backbones.
- Validación de pipelines multimodales: sirve como prueba de integración de SigLIP, LFM2.5 y un proyector en un entorno local con BF16 en CUDA y FP32 en CPU.
- Auditoría de resultados: `review.py` recalcula los recuentos de test a partir de las predicciones guardadas usando solo la biblioteca estándar de Python, útil para revisiones independientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los únicos datos son los recuentos del experimento:

| Checkpoint | Entrenamiento | Pares sintéticos | Fotos reales | Pares reales |
|---|---|---|---|---|
| `B1-e1` | 72 actualizaciones sobre formas | 48/48 | 148/206 | 50/103 |
| `B2-e2` (por defecto) | B1 + 80 actualizaciones sobre VQAv2 | 48/48 | 165/206 | 64/103 |

Además, en el conjunto de test real `B2` mejoró las respuestas rojas de 60 a 95 sobre 103, pero redujo las azules de 88 a 70. Son subconjuntos locales de retención, no puntuaciones oficiales de VQAv2.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los backbones son SigLIP base patch16-224 y LFM2.5-1.2B-Instruct, y la referencia se ejecuta en BF16 sobre CUDA, lo que sitúa la inferencia en el rango de una GPU consumer con varios GB de memoria.
- GPU recomendadas: no disponible; el autor solo indica BF16 en CUDA como dispositivo de referencia.
- Compatibilidad con GPU consumer: no se especifican modelos concretos; `--device cpu` funciona en FP32 pero puede dar resultados distintos.
- Despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI. La ejecución es mediante `predict.py` con PyTorch y los backbones descargados en el primer uso; para uso offline se pasan `--vision PATH --language PATH` a las instantáneas locales.
- Latencia y throughput: no disponibles.
- Espacio en disco: se requiere `HF_HOME` en un disco con espacio suficiente para ambos backbones; el tamaño del repositorio es de 0,0 GB porque no incluye los backbones.

## Comparativa con modelos similares

No disponible. La model card no incluye comparaciones con otros proyectores ni con VLMs de referencia; los únicos términos de comparación internos son los checkpoints `B1-e1` y `B2-e2` y la rama sintética frente a la de datos reales.

## Limitaciones y advertencias

- No es un VLM autónomo: es un experimento controlado con un único componente entrenado y un objetivo restringido a nombres de color.
- Una respuesta de color no demuestra anclaje al objeto; no hay verificación de que el modelo atienda a la región correcta de la imagen.
- Ambos checkpoints entrenados solo produjeron rojo o azul en el conjunto de test real, lo que refleja un espacio de respuestas muy limitado.
- No debe usarse como sistema general de VQA, OCR ni de medición de color.
- Sesgos no documentados más allá de la distribución de los datos de VQAv2 filtrados y de los pares sintéticos; el autor declara un único seed y dos clases de respuesta.
- Riesgo de alucinación no evaluado fuera del dominio de color.
- Licencia: el código es Apache 2.0, pero los pesos del proyector no tienen licencia de redistribución ni comercial concedida en esta publicación; los backbones no se incluyen y dependen de las licencias de SigLIP y de la licencia LFM de origen.
- No cargar el proyector como modelo de lenguajes de Transformers ni como adaptador PEFT.
- Diferencias de hardware y de versiones de librerías pueden alterar los resultados; `--device cpu` usa FP32 y puede diferir de la referencia en BF16 CUDA.
- Solo inglés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yanpeng051821/siglip-lfm2.5-color-projector
- Conjunto de datos: https://huggingface.co/datasets/yanpeng051821/paired-color-qa
- Backbone visual: https://huggingface.co/google/siglip-base-patch16-224
- Backbone de lenguaje: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Anotaciones de VQAv2: https://visualqa.org/download.html
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Ficheros referenciados en el repositorio: `REPORT.md`, `training/run_alignment_colors.py`, `results/`, `projector_config.json`, `results/protocol.json`, `results/steps.jsonl`, `results/selection.json`, `LICENSE-CODE.txt`, `LICENSE-LFM.txt`

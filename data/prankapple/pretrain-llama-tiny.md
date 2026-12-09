# Prankapple/Pretrain-Llama-Tiny

## Resumen

Pretrain-Llama-Tiny es un modelo de lenguaje causal de estilo Llama, extremadamente pequeño, publicado por el usuario Prankapple en Hugging Face. Con 3.000.384 parámetros reales (verificados en los pesos safetensors), su propósito no es competir con modelos de producción, sino servir como demostración funcional de la librería Pretrain, una herramienta Python de código abierto para preentrenamiento y ajuste fino de redes neuronales. El modelo se entrena desde cero sobre el dataset TinyStories, un corpus de cuentos cortos y simples diseñado específicamente para experimentar con modelos de lenguaje de escala reducida.

La arquitectura es un transformer causal de tipo Llama con tokenizador BPE de 4.096 tokens de vocabulario y una longitud de secuencia de 256 tokens. La configuración declarada contempla 1.500 pasos de entrenamiento con un lote de 32 y un máximo de 20 millones de tokens, aunque la propia model card advierte que estos valores describen la configuración solicitada y deben verificarse contra el modelo guardado. El resultado es un modelo que genera texto narrativo muy simple, sin capacidad de razonamiento complejo ni instrucciones.

Su relevancia es fundamentalmente educativa y de investigación: permite reproducir un pipeline completo de preentrenamiento en minutos, entender el comportamiento de modelos minúsculos y validar la infraestructura de la librería Pretrain. No está pensado para aplicaciones reales, y su licencia Apache-2.0 facilita su uso como material didáctico y base de experimentación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal de estilo Llama |
| Parámetros totales | 3.000.384 (3M configurados) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (seq_len de entrenamiento) |
| Tipos de cuantización | No disponible (pesos safetensors en precisión original; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible (entrenado sobre TinyStories, predominantemente inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch) |
| Tokenizador | BPE, vocabulario de 4.096 tokens |
| Pasos de entrenamiento | 1.500 (configurados) |
| Dataset | roneneldan/TinyStories |
| Framework | PyTorch |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal con atención completa, en la línea de Llama, pero a una escala mínima: 3 millones de parámetros frente a los miles de millones de los modelos convencionales. El tokenizador es BPE con un vocabulario de 4.096 tokens, dimensionado para el vocabulario limitado de TinyStories. La longitud de secuencia de entrenamiento es de 256 tokens, lo que restringe severamente el contexto manejable en inferencia.

El entrenamiento se realizó con la librería Pretrain mediante una llamada a `pretrain_text` sobre el dataset TinyStories, con `params="3M"`, `max_tokens=20_000_000`, `max_steps=1500` y `batch_size=32`. No se documenta uso de RLHF, DPO ni ajuste por instrucciones; se trata de un preentrenamiento puro de modelado de lenguaje. La model card advierte explícitamente que la configuración descrita corresponde a la solicitud de entrenamiento y que el recuento real de parámetros y los pasos completados deben verificarse a partir del modelo guardado; el dato de safetensors confirma 3.000.384 parámetros, coherente con la configuración de 3M. No se detallan innovaciones técnicas adicionales como decodificación especulativa, atención lineal o arquitecturas híbridas.

## Capacidades

- Generación de texto narrativo simple en inglés, limitado a cuentos cortos y frases sencillas propias del dominio TinyStories.
- Continuación de texto a partir de un prefijo, con un máximo práctico de 256 tokens de contexto.
- Modelado de lenguaje causal puro; no dispone de modo de razonamiento ni de etiquetas think.
- Sin soporte de tool calling ni function calling.
- Sin capacidades de agente ni razonamiento multi-paso.
- Sin capacidades multimodales (ni visión ni audio).
- Multilingüismo no disponible; el entrenamiento se limita al corpus TinyStories, mayoritariamente en inglés.
- No está ajustado por instrucciones, por lo que no responde a comandos en formato conversacional.

## Casos de uso

- Docencia y formación en preentrenamiento: el modelo permite recorrer el ciclo completo de entrenamiento de un transformer causal en minutos, con un coste computacional mínimo, y observar cómo evoluciona la generación de texto con el número de pasos.
- Validación de la librería Pretrain: sirve como caso de referencia para comprobar que la API `pretrain_text` funciona correctamente con tokenizadores BPE y datasets de Hugging Face antes de escalar a configuraciones mayores.
- Experimentos de tokenización: al tener un vocabulario BPE de 4.096 tokens, es útil para estudiar el efecto del tamaño del vocabulario en la calidad de la generación y en la longitud efectiva de las secuencias.
- Investigación sobre modelos pequeños: permite reproducir estudios sobre leyes de escala, sobreajuste y coherencia en modelos de pocos millones de parámetros usando TinyStories como banco de pruebas controlado.
- Pruebas de infraestructura de inferencia: su tamaño de 0,1 GB y su carga trivial permiten validar pipelines de despliegue, scripts de generación y entornos de CI sin consumir recursos de GPU.
- Generación de cuentos sintéticos de juguete: puede producir microcuentos para pruebas de interfaces, demos o datasets sintéticos de baja exigencia, siempre con revisión humana por su baja coherencia.
- Reproducibilidad de experimentos: al estar el código de entrenamiento incluido en la model card, facilita la replicación exacta de resultados en entornos académicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (3M de parámetros ocupan unos 12 MB en pesos, más el tokenizador y el estado de activaciones para secuencias de 256 tokens); cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; no requiere A100, H100 ni RTX 4090. Una GTX 1050 o una iGPU moderna son suficientes.
- Cabe en GPU consumer: sí, en todas las generaciones recientes y en la mayoría de integradas.
- Opciones de despliegue: carga directa con PyTorch y la librería Pretrain; también es viable exportarlo a GGUF y ejecutarlo con llama.cpp u Ollama, aunque no se documentan conversiones oficiales. vLLM y TGI no están pensados para modelos de este tamaño y no se recomiendan.
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamaño del modelo, la generación de 100 tokens debería completarse en milisegundos en GPU y en pocos segundos en CPU, aunque no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Pretrain-Llama-Tiny | 3M | 256 | Apache-2.0 | Hugging Face | Demostración de la librería Pretrain sobre TinyStories |
| Modelos TinyStories de referencia (p. ej., variantes de 1M-10M publicadas por la comunidad) | 1M-10M | 256-512 | Variable | Hugging Face | Entrenados sobre el mismo dataset; comparación cualitativa, sin benchmarks oficiales disponibles |
| GPT-2 small | 124M | 1.024 | MIT | Hugging Face | Modelo pequeño de propósito general, muy superior en parámetros y contexto |
| SmolLM-135M | 135M | 2.048 | Apache-2.0 | Hugging Face | Modelo pequeño moderno con entrenamiento a mayor escala; no comparable en rendimiento por diferencia de tamaño |

No se dispone de resultados de benchmarks que permitan una comparación cuantitativa rigurosa con estas alternativas.

## Limitaciones y advertencias

- Conocimiento lingüístico muy limitado: el modelo solo ha visto cuentos simples de TinyStories y no maneja vocabulario ni estructuras complejas.
- No está ajustado por instrucciones: no responde a comandos ni mantiene conversaciones; solo continúa texto.
- Salidas potencialmente repetitivas o incoherentes, incluso dentro del dominio de cuentos infantiles.
- Contexto máximo de 256 tokens, insuficiente para documentos, diálogos largos o código.
- Sin capacidades de razonamiento, matemáticas, código ni tool calling.
- Riesgo de alucinación alto en cualquier dominio fuera de TinyStories; no debe usarse para generar información factual.
- Sesgos no evaluados: no se documenta ningún análisis de sesgos del dataset ni del modelo.
- No apto para producción: la propia model card lo desaconseja explícitamente.
- Licencia Apache-2.0 para el modelo, pero el dataset TinyStories tiene sus propios términos que deben revisarse antes de redistribuir datos derivados.
- La model card advierte que los valores de configuración pueden no coincidir exactamente con el estado guardado; conviene verificar parámetros y pasos antes de citar resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Prankapple/Pretrain-Llama-Tiny
- Documentación de Pretrain: https://pretrain-lib.github.io/pretrain/documentation
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- PyTorch: https://pytorch.org/
- Hugging Face: https://huggingface.co/

# patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4-s2_ILSR.1000.5248

## Resumen

webshop_Llama-3.2-3B_SRreal_bs4-s2_ILSR.1000.5248 es un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio: concretamente, los pesos correspondientes al paso 1.000 de un schedule de entrenamiento de 5.248 pasos, dentro de un experimento denominado imagined-experience (repositorio github.com/patrickamadeus/imagined-experience, rama repro/srreal, run srrws_s2, brazo SRreal). El modelo está pensado para tareas del entorno WebShop, un benchmark de agentes que deben navegar una tienda online simulada para comprar productos a partir de instrucciones en lenguaje natural.

El modelo conserva la arquitectura y el tamaño del Llama-3.2-3B-Instruct original: 3.606.752.256 parámetros en formato safetensors, lo que lo sitúa en la gama de modelos pequeños aptos para GPU de consumo. El repositorio ocupa 7,2 GB e incluye únicamente los pesos, junto con una carpeta resume/ que contiene la configuración exacta de entrenamiento, hashes del dataset y el commit de git utilizado.

Su relevancia es fundamentalmente de investigación: se trata de un artefacto reproducible de un experimento de ajuste fino para agentes, no de un modelo listo para producción. No registra descargas ni likes, no declara idiomas soportados y no incluye resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (la del modelo base Llama-3.2-3B-Instruct es 131.072 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se declaran versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.2-3B-Instruct: un transformer decoder-only denso de aproximadamente 3.600 millones de parámetros, con atención por grupos (GQA) y las innovaciones propias de la familia Llama 3.2. Sobre esta base, el autor ha aplicado un ajuste fino cuyo detalle exacto de hiperparámetros, composición del dataset y metodología (SFT, RL, DPO u otra) no se especifica en la model card más allá de la referencia al repositorio imagined-experience y al brazo SRreal.

El checkpoint corresponde al paso 1.000 de un schedule de 5.248 pasos, con tamaño de batch 4 y semilla 2 (según la nomenclatura bs4-s2). El nombre ILSR.1000.5248 sugiere un esquema de entrenamiento por iteraciones con un identificador ILSR y el paso concreto. La model card indica que solo se publican los pesos: el estado del optimizador permanece en la máquina de entrenamiento. La carpeta resume/ contiene la configuración de entrenamiento, hashes del dataset y el commit de git, lo que facilita la reproducibilidad del experimento. No se documentan innovaciones técnicas adicionales como decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del modelo base Llama-3.2-3B-Instruct.
- Ejecución de tareas de agente en el entorno WebShop: interpretar instrucciones de compra y seleccionar acciones sobre una tienda simulada.
- Razonamiento multi-paso orientado a la navegación de entornos con estado (búsqueda de productos, selección de opciones, confirmación de compra).
- Capacidad de seguir instrucciones en formato chat, propia del modelo Instruct del que parte.
- Soporte de tool calling / function calling: no confirmado en la información disponible para este ajuste concreto.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación en agentes de compra: el modelo sirve como punto de partida para reproducir o comparar experimentos del entorno WebShop, ya que se publica con la configuración y los hashes del dataset en resume/.
- Evaluación de ajustes finos intermedios: al ser un checkpoint del paso 1.000 de 5.248, permite estudiar la evolución del comportamiento del agente a lo largo del entrenamiento y comparar con checkpoints posteriores.
- Reproducibilidad académica: la inclusión del commit de git y los hashes del dataset facilita replicar exactamente el entrenamiento en una máquina propia.
- Prototipado de asistentes de compra simulados: se puede desplegar en un entorno de tienda sintética para probar políticas de decisión antes de llevarlas a un sistema real.
- Fine-tuning posterior: al estar en formato safetensors y con licencia llama3.2, puede servir como base para nuevos ajustes en tareas de agente o de instrucciones.
- Estudio de dinámicas de entrenamiento: el nombre del run y el brazo (SRreal) permiten analizar el efecto de distintas variantes del experimento sobre el rendimiento del agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en precisión completa (fp16/bf16) se requieren aproximadamente 7,2 GB solo para los pesos, más overhead de activaciones y caché KV; en cuantización de 8 bits, alrededor de 4 GB; en 4 bits, alrededor de 2,5 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue en fp16 con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para fp16 con margen suficiente.
- GPU de consumo: cabe en tarjetas con 8 GB o más en cuantización de 4 u 8 bits (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 3070). En fp16 requiere al menos 12-16 GB para operar con comodidad.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate, siempre que se conviertan los pesos safetensors al formato correspondiente (no se publican GGUF).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRreal_bs4-s2_ILSR.1000.5248 | 3.606.752.256 | no disponible | llama3.2 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3.210 millones (aprox.) | 131.072 tokens | llama3.2 | Hugging Face, ampliamente utilizado |
| Qwen2.5-3B-Instruct | 3.090 millones (aprox.) | 32.768 tokens | Apache 2.0 | Hugging Face |
| Mistral-7B-Instruct-v0.3 | 7.250 millones (aprox.) | 32.768 tokens | Apache 2.0 | Hugging Face |

Nota: los datos de los modelos comparativos son aproximados y proceden del conocimiento general de sus model cards; no se han verificado en la información proporcionada para esta ficha. El modelo objeto de la ficha es un ajuste fino del primero de la lista, por lo que su comparación directa con alternativas de propósito general no refleja su rendimiento específico en WebShop, que no se ha publicado.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 1.000 de 5.248): su rendimiento puede ser inferior al de un modelo entrenado hasta el final del schedule.
- No se han publicado benchmarks ni evaluaciones en la información disponible, por lo que no hay evidencia cuantitativa de su calidad.
- No se declaran idiomas soportados; el comportamiento multilingüe es incierto.
- Riesgo de alucinación inherente a los modelos de 3B, especialmente en tareas de agente con estado.
- Sesgos conocidos: no documentados en la model card; se heredan los del modelo base Llama-3.2-3B-Instruct.
- Licencia llama3.2: el uso comercial está sujeto a los términos de la licencia de Meta para Llama 3.2, que incluyen restricciones y obligaciones de atribución.
- El repositorio no incluye el estado del optimizador ni scripts de conversión a GGUF; el despliegue en llama.cpp u Ollama requiere trabajo adicional.
- Modelo orientado a investigación y reproducibilidad, no a producción: 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4-s2_ILSR.1000.5248
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/

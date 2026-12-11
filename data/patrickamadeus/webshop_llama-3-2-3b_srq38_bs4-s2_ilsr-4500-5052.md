# patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4-s2_ILSR.4500.5052

## Resumen

webshop_Llama-3.2-3B_SRq38_bs4-s2_ILSR.4500.5052 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un experimento de investigación, no de un modelo de propósito general: el nombre del repositorio codifica el entorno (WebShop), el modelo base, el identificador de la ejecución (SRq38), el tamaño de batch (bs4), la semilla o etapa (s2) y el paso de entrenamiento (4500 de un total de 5052). El autor lo describe como un artefacto de un pipeline de entrenamiento reproducible vinculado al repositorio github.com/patrickamadeus/imagined-experience.

El modelo conserva la arquitectura original de Llama 3.2 3B Instruct: un transformer decoder-only denso de 3.606.752.256 parámetros reales según los pesos en safetensors. No se trata de un modelo MoE ni de una arquitectura híbrida. El ajuste se orienta, por el nombre y el contexto del repositorio, a tareas de agente en el entorno WebShop (navegación y compra en una tienda simulada), un benchmark clásico de agentes basados en lenguaje.

Su relevancia es limitada fuera del ámbito de la investigación: cuenta con 0 descargas y 1 like en el momento de la consulta, y la model card es mínima (solo indica licencia, modelo base y metadatos del paso de entrenamiento). No se publican resultados de benchmarks, composición del dataset ni detalles de hiperparámetros más allá de la referencia al repositorio de GitHub. Es, por tanto, un checkpoint intermedio de un experimento de ajuste con instrucciones/refuerzo sobre Llama 3.2 3B, útil para quien quiera reproducir o auditar el pipeline, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Llama 3.2 3B Instruct: 128.000 tokens segun la model card del modelo base, no confirmado en este checkpoint) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible (se heredan los del modelo base, pero no se especifican en esta ficha) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only denso con 3.606 millones de parámetros. El ajuste fino se realizó sobre un schedule de 5.052 pasos, y este checkpoint corresponde al paso 4.500. El nombre del repositorio sugiere un entrenamiento con batch size 4 (bs4) y una semilla o etapa s2, dentro de una ejecución identificada como SRq38 y una rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`. El autor indica que el estado del optimizador permanece en la máquina de entrenamiento y que el directorio `resume/` contiene la configuración exacta, los hashes del dataset y el commit de git.

No se detalla en la información disponible la composición del dataset, el número de tokens de entrenamiento, ni si se emplearon técnicas de RLHF, DPO o ajuste supervisado. El nombre "WebShop" y la estructura del repositorio apuntan a un ajuste orientado a agentes en entornos interactivos (toma de decisiones multi-paso, navegación y compra en una tienda simulada), pero no se confirma en la model card. No se documentan innovaciones arquitectónicas propias; el checkpoint conserva la arquitectura y el tokenizador del modelo base.

## Capacidades

- Generación de texto y razonamiento conversacional heredados de Llama 3.2 3B Instruct.
- Ajuste específico (presuntamente) para tareas de agente en el entorno WebShop: navegación de catálogo, selección de productos y finalización de compras simuladas.
- Soporte de instrucciones multi-turno, según el modelo base.
- Capacidades de tool calling y function calling: no confirmadas en este checkpoint; el modelo base Llama 3.2 3B Instruct las soporta, pero no hay evidencia de que el ajuste las preserve o refuerce.
- Capacidades multilingües: no documentadas en esta ficha; dependen del modelo base.
- Modo "thinking" o razonamiento extendido: no disponible.
- Visión o audio: no soportado (modelo solo texto).

## Casos de uso

- Investigación en agentes de compra simulada: el checkpoint puede evaluarse en el entorno WebShop para medir la tasa de éxito de compra y la eficiencia de pasos, comparándolo con el modelo base sin ajustar.
- Reproducción de experimentos de ajuste fino: el directorio `resume/` con configuración, hashes y commit permite replicar el entrenamiento y auditar la metodología.
- Estudio de la degradación o mejora por sobreajuste: al ser un checkpoint intermedio (paso 4.500 de 5.052), sirve para analizar la evolución del rendimiento a lo largo del schedule.
- Generación de trayectorias sintéticas para entornos de tienda: el modelo puede producir secuencias de acciones (buscar, filtrar, comprar) que alimenten datasets de agentes.
- Evaluación de la transferencia de instrucciones: comparar el comportamiento del checkpoint frente al modelo base en tareas de instrucción general para detectar olvido catastrófico.
- Base para ajustes posteriores en dominios de comercio electrónico: al estar ya adaptado a un entorno de compras, puede servir como punto de partida para fine-tunes específicos de atención al cliente o recomendación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomiendan 10-12 GB.
- Cuantización a 8 bits: alrededor de 4 GB de pesos; a 4 bits, alrededor de 2 GB, aunque no se publican versiones GGUF oficiales y habría que generarlas con herramientas como llama.cpp.
- GPU recomendadas: A100 40 GB, H100 80 GB para entrenamiento o lotes grandes; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia cómoda en fp16.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores en fp16; en 8 GB solo con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (requiere conversión a GGUF), transformers con PyTorch.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRq38_bs4-s2_ILSR.4500.5052 | 3.606 M | no disponible | llama3.2 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3.212 M (3B) | 128.000 tokens | llama3.2 | Hugging Face, ampliamente disponible |
| Qwen2.5-3B-Instruct | 3.090 M | 32.768 tokens | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3.820 M | 128.000 tokens | MIT | Hugging Face |

La comparación es aproximada: el checkpoint aquí descrito no publica benchmarks ni contexto verificado, por lo que no puede establecerse una comparación de rendimiento rigurosa. El modelo base Llama-3.2-3B-Instruct y Qwen2.5-3B-Instruct son las alternativas naturales para tareas generales de instrucción; Phi-3.5-mini-instruct es comparable en tamaño y contexto.

## Limitaciones y advertencias

- Modelo de investigación con 0 descargas y sin benchmarks publicados; no hay evidencia de su calidad frente al modelo base.
- La model card es mínima: no se documentan datos de entrenamiento, hiperparámetros completos ni evaluación.
- Riesgo de sobreajuste al entorno WebShop y de olvido catastrófico en tareas generales, dado el ajuste específico.
- Riesgo de alucinación inherente a los modelos de 3B, especialmente en razonamiento multi-paso.
- Capacidades multilingües y de tool calling no verificadas en este checkpoint.
- Licencia Llama 3.2 Community License: permite uso comercial con restricciones (entre ellas, la cláusula de nomenclatura "Built with Llama" y límites para empresas con más de 700 millones de usuarios mensuales); es necesario revisar el texto completo antes de un uso en producción.
- El checkpoint corresponde al paso 4.500 de 5.052; no es el modelo final del schedule, por lo que su rendimiento puede no representar el del entrenamiento completo.
- No se publican cuantizaciones oficiales; cualquier GGUF o AWQ tendría que generarse y validarse de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4-s2_ILSR.4500.5052
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento referenciado: https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/

# patrickamadeus/webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.2500.5248

## Resumen

`webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.2500.5248` es un ajuste fino completo (*full fine-tune*) de `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario de Hugging Face `patrickamadeus`, orientado a la tarea de compra online del benchmark WebShop. No es un modelo de propósito general, sino un checkpoint experimental de investigación dentro del repositorio `imagined-experience`, cuyo objetivo es evaluar si un modelo de mundo (*world model*) entrenado sobre transiciones (estado, acción) → siguiente observación mejora el aprendizaje por imitación posterior sobre trayectorias expertas.

El entrenamiento se organiza en dos etapas: primero, un ajuste sobre 18.911 filas de modelo de mundo (transiciones expertas reales más alternativas generadas por el propio Llama-3.2-3B-Instruct sin memoria), completado a las 4.728 actualizaciones (1,00 época); después, un ajuste sobre 15.678 filas expertas de `osunlp/early-experience` (`webshop/expert_sft.jsonl`), del que se publica una instantánea en el paso 2.500 de una planificación de 5.248 pasos (0,64 épocas).

El checkpoint tiene 3.606.752.256 parámetros en pesos safetensors (7,2 GB de repositorio) y se distribuye bajo licencia `llama3.2`. Su relevancia es acotada: sirve como evidencia reproducible de una ablación concreta (brazo `IWMnomem`, sin memoria) y no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en bf16) |
| Idiomas soportados | no disponibles (no declarados en la model card) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only con 3.606.752.256 parámetros. El ajuste es completo (no LoRA ni QLoRA) mediante LlamaFactory SFT, con learning rate 1e-5, planificación coseno con 3 % de warmup por etapa, precisión bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

La etapa 1 (`WM.4728.4728`) entrena el modelo como modelo de mundo sobre 18.911 filas de pares (estado, acción) → siguiente observación, combinando transiciones expertas con observaciones reales y alternativas propuestas por Llama-3.2-3B-Instruct usando el mismo simulador sin memoria (`MEMOSIM_MEMORY=none`). Se completó 1,00 época en 4.728 actualizaciones. La etapa 2 (`IL.2500.5248`) parte de los pesos de la etapa 1 y entrena imitación sobre 15.678 filas expertas de `osunlp/early-experience`; el checkpoint publicado corresponde al paso 2.500 de 5.248 (0,64 épocas), por lo que es una instantánea a mitad de planificación y no el modelo final. El lote efectivo es de 4 filas por actualización. El estado del optimizador no se publica; el directorio `resume/` del repositorio contiene la configuración exacta, los hashes del dataset y el commit de git.

## Capacidades

- Generación de texto autoregresiva dentro del dominio de WebShop: interpretar observaciones de la tienda y emitir la siguiente acción.
- Modelado de mundo: predecir la siguiente observación a partir de un estado y una acción, capacidad entrenada explícitamente en la etapa 1.
- Aprendizaje por imitación de trayectorias expertas de compra online (etapa 2).
- Razonamiento multi-paso acotado: la evaluación usa episodios de 15 pasos con temperatura 0,4.
- Capacidades heredadas de Llama-3.2-3B-Instruct (generación general, código, matemáticas básicas, tool calling) presentes en los pesos base, aunque no evaluadas ni garantizadas tras el ajuste.
- Capacidades multilingües: no disponibles como dato declarado; el entrenamiento se realizó sobre datos en inglés de WebShop.
- No se declara modo de razonamiento extendido, visión, audio ni otras modalidades.

## Casos de uso

- Investigación en agentes de compra online: reproducir la ablación `IWMnomem` del repositorio `imagined-experience` y comparar el efecto de un modelo de mundo sin memoria frente a otras variantes, usando el checkpoint como punto de control intermedio.
- Evaluación de modelos de mundo en entornos simulados: emplear la etapa 1 para medir la calidad de predicción de la siguiente observación en WebShop con las 18.911 filas de transiciones.
- Estudio de currículos de entrenamiento en dos fases: analizar si preentrenar con transiciones (estado, acción) → observación mejora la imitación posterior sobre 15.678 trayectorias expertas.
- Reproducibilidad de experimentos: el directorio `resume/` con configuración, hashes y commit permite reconstruir el entrenamiento y verificar resultados con semilla 0.
- Análisis de checkpoints intermedios: comparar el rendimiento en el paso 2.500 frente al paso final 5.248 para estudiar la dinámica de convergencia en tareas de decisión secuencial.
- Base para ajustes posteriores en dominios de comercio electrónico: partir de estos pesos (con la licencia `llama3.2`) para SFT adicional sobre datos propios de navegación y selección de productos.

## Benchmarks y rendimiento

Evaluación declarada en la model card sobre WebShop: 256 episodios muestreados como en la validación de `verl-agent` (semillas 1000+, 1.000 productos, objetivos sintéticos), 15 pasos, temperatura 0,4, con los pesos del paso 2.500 de 5.248.

| Metrica | Valor |
|---|---|
| Success rate | 18,0 |
| Score | 32,2 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más caché KV para 4.096 tokens de contexto; en la práctica, entre 9 y 11 GB según lote y longitud.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (cuantizaciones no publicadas por el autor, pero aplicables a partir de los safetensors).
- GPU recomendadas para bf16: A100 40 GB, H100 80 GB, L40S o A10G; para cuantización 4/8 bits, RTX 4090, RTX 3090 o RTX 4080.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bf16 sin problemas, y en GPUs de 8-12 GB con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir los pesos a GGUF, y transformers con `AutoModelForCausalLM`.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento WebShop | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.2500.5248`) | 3,61 B | 4.096 tokens | Success 18,0; Score 32,2 | llama3.2 | Hugging Face, 30 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | 3,21 B | 128.000 tokens (modelo base) | no disponible | llama3.2 | Hugging Face, ampliamente disponible |
| Otros ajustes de WebShop sobre Llama-3.2-3B | no disponible | no disponible | no disponible | llama3.2 | no disponible |

No se dispone de datos comparativos publicados frente a alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 2.500 de 5.248 en la etapa de imitación (0,64 épocas), por lo que no representan el modelo final del plan de entrenamiento.
- Dominio muy restringido: el ajuste se realizó exclusivamente sobre datos de WebShop en inglés; el rendimiento fuera de ese entorno no está caracterizado.
- Riesgo de alucinación: como todo modelo generativo, puede emitir acciones u observaciones plausibles pero incorrectas; en WebShop esto se traduce en episodios fallidos.
- Sesgos: no se han publicado análisis de sesgo; los datos provienen de un simulador de compras con 1.000 productos y objetivos sintéticos, lo que introduce sesgo de dominio.
- Idiomas: no declarados; se espera degradación fuera del inglés.
- Licencia `llama3.2`: impone restricciones de uso comercial y obligaciones de atribución ("Built with Llama"); es necesario revisar los términos completos antes de cualquier despliegue.
- Repositorio de bajo uso (30 descargas, 1 like) y sin pipeline declarado, lo que reduce la probabilidad de soporte o mantenimiento.
- El estado del optimizador no se publica, por lo que reanudar el entrenamiento exactamente desde este punto requiere reconstruirlo a partir de `resume/`.
- No se declaran cuantizaciones oficiales; cualquier GGUF o versión de 4/8 bits sería una conversión de terceros no verificada por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.2500.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`; archivos `report/DESIGN.md`, `report/DECISIONS.md`, `HF_UPLOAD.md`)
- Dataset de trayectorias expertas: `osunlp/early-experience` (`webshop/expert_sft.jsonl`)
- Benchmark WebShop: no se proporciona URL en la información disponible.

# patrickamadeus/alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.4500.5234

## Resumen

Checkpoint intermedio de un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` sobre tareas de agente en el entorno ALFWorld (TextWorld, tareas del hogar). El modelo lo publica el usuario `patrickamadeus` como parte del proyecto de investigacion `imagined-experience`, en la rama `repro/srreal`, y corresponde al brazo experimental `IWMmemosim` con batch efectivo de 16 filas por paso.

El entrenamiento tiene dos etapas: primero un "world model" (prediccion de la siguiente observacion a partir de estado y accion, 59.495 filas) y despues ajuste supervisado con 21.335 filas expertas de ALFWorld. Los pesos subidos son una instantanea en el paso 4.500 de un calendario de 5.234 pasos, es decir, la segunda etapa no esta completada. El autor reporta una tasa de exito de 77,3 sobre 128 episodios del split `seen` de ALFWorld.

Es relevante porque documenta un experimento reproducible de ajuste de un modelo de 3B para razonamiento multi-paso con acciones y observaciones en un entorno textual, con configuracion de entrenamiento y hashes de dataset publicados en el repositorio. La ficha se limita a los datos disponibles en la model card y los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` |
| Parametros totales | 3.606.752.256 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento); contexto nativo del modelo base: no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no se indica GGUF ni cuantizaciones) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (tamano del repo: 7,2 GB) |

## Arquitectura y entrenamiento

Arquitectura Llama 3.2 de 3B parametros, decoder-only con atencion causal, ajustada integramente (no LoRA) mediante LlamaFactory SFT. Hiperparametros declarados: learning rate 1e-5, calendario coseno con 3% de warmup por etapa, precision bf16, paged AdamW de 8 bits, longitud maxima 4.096 tokens y semilla 0. El batch efectivo es de 16 filas por paso, donde un paso equivale a una actualizacion del optimizador.

El entrenamiento consta de dos etapas encadenadas. La etapa 1 (`WM.3719.3719`) entrena filas de world model: pares (estado, accion) que predicen la siguiente observacion, con 59.495 filas que combinan transiciones expertas con la observacion real siguiente y alternativas generadas por el propio Llama-3.2-3B-Instruct con MemoSim r2 (descrito como Qwen3.8-27B-FP8 con memoria completa). Se ejecutan 3.719 pasos, equivalentes a 1,00 epoca. La etapa 2 (`IL.4500.5234`) parte de los pesos de la etapa 1 y entrena con 21.335 filas expertas publicadas en `osunlp/early-experience` (`alfworld/expert_sft.jsonl`); el checkpoint subido corresponde al paso 4.500 de 5.234, es decir, 3,37 epocas sobre esas filas, con la etapa inacabada.

## Capacidades

- Generacion de texto y razonamiento multi-paso orientado a tareas de agente en entornos textuales (ALFWorld).
- Prediccion de la siguiente observacion dado un estado y una accion, gracias a la etapa de world model.
- Ejecucion de secuencias de acciones en tareas del hogar de TextWorld (buscar, coger, colocar, abrir, etc.).
- Soporte de tool calling / function calling: no disponible explicitamente en la informacion proporcionada (heredado del modelo base, no verificado en la model card).
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles; el modelo base es solo texto.

## Casos de uso

- Evaluacion de agentes en ALFWorld: el checkpoint sirve para reproducir el resultado reportado (77,3 de exito en 128 episodios del split `seen` con 50 pasos y temperatura 0,4) y comparar con otras variantes del brazo IWM.
- Investigacion en world models para agentes: la etapa 1 permite estudiar la calidad de la prediccion de observaciones y su efecto en el ajuste posterior con filas expertas.
- Generacion de datos sinteticos de transiciones: el modelo puede proponer observaciones alternativas para aumentar datasets de entornos textuales, tal como se uso en la propia etapa 1.
- Prototipado de agentes de bajo coste: con 3,6B parametros y pesos en safetensors, es viable ejecutarlo en una GPU consumer para experimentos de politica en entornos de texto.
- Analisis de reproducibilidad: el repositorio incluye `resume/` con configuracion exacta, hashes de dataset y commit de git, util para auditorias de experimentos de ajuste fino.
- Baseline para ablaciones de memoria y simulacion: al estar etiquetado como brazo `IWMmemosim`, sirve como punto de comparacion frente a otros brazos del mismo estudio.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Condiciones |
|---|---|---|---|
| ALFWorld (split `seen`) | Tasa de exito | 77,3 | 128 episodios, semillas 1000+, 50 pasos, temperatura 0,4, pesos en el paso 4.500 de 5.234 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB de pesos mas overhead de activaciones y cache KV; el tamano del repo (7,2 GB) coincide con pesos en bf16.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB; en 4 bits: alrededor de 2,5 GB (estimacion a partir del numero de parametros, no publicada por el autor).
- GPU recomendadas: A100, H100 o L40S para entrenamiento y evaluacion a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en bf16 y con 4-6 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers; el autor no documenta ninguna en concreto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`alfworld_Llama-3.2-3B_IWMmemosim_bs16`) | 3,6B | 4.096 en entrenamiento | 77,3 (seen, 128 episodios) | llama3.2 | Hugging Face, 22 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | 3,2B | no disponible en la informacion | no disponible | llama3.2 | Hugging Face |
| `osunlp/early-experience` (datos expertos ALFWorld) | no aplica (dataset) | no aplica | no disponible | no disponible | Hugging Face |

No se dispone de datos comparativos de otros agentes ajustados para ALFWorld en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: la etapa 2 esta en el paso 4.500 de 5.234, por lo que los pesos no corresponden al modelo final del calendario.
- Alcance muy especifico: el ajuste se ha hecho sobre ALFWorld y filas de world model; el rendimiento fuera de ese dominio no esta documentado y puede degradarse respecto al modelo base.
- Riesgo de alucinacion en la prediccion de observaciones: la etapa 1 incluye observaciones alternativas generadas por otro modelo, lo que puede introducir transiciones no reales en la politica aprendida.
- Idiomas no documentados: no se declara que idiomas soporta el ajuste; se asume herencia del modelo base, sin verificar.
- Licencia `llama3.2`: impone restricciones de uso comercial y requiere aceptar los terminos de Llama 3.2; conviene revisarlos antes de produccion.
- Sin cuantizaciones publicadas: no hay GGUF ni versiones cuantizadas en el repo, por lo que el despliegue en consumer requiere convertir los pesos.
- Sin pipeline declarado en el Hub y con solo 22 descargas y 0 likes: no hay evidencia de uso en produccion ni de validacion externa.
- Parametros de evaluacion concretos (temperatura 0,4, 50 pasos) condicionan el resultado reportado; valores distintos pueden cambiar la tasa de exito.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.4500.5234
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Rama de reproduccion: `repro/srreal` en el repositorio anterior
- Dataset experto: `osunlp/early-experience` (`alfworld/expert_sft.jsonl`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct

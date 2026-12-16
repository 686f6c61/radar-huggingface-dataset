# patrickamadeus/alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.1000.5234

## Resumen

Checkpoint intermedio de un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` sobre tareas del entorno ALFWorld (TextWorld, tareas domesticas). Lo publica el usuario `patrickamadeus` como parte del proyecto de investigacion `imagined-experience`, en la rama `repro/srreal`, brazo experimental `IWMrealshared`. No es un modelo de proposito general, sino un artefacto de investigacion: los pesos corresponden al paso 1.000 de una etapa de 5.234 pasos de entrenamiento supervisado (SFT) sobre filas de experto.

El entrenamiento tiene dos etapas: primero un "world model" (59.495 filas de transiciones estado+accion -> siguiente observacion, 1 epoca completa, paso 3.719 de 3.719) y despues imitacion de experto (21.335 filas de `osunlp/early-experience` `alfworld/expert_sft.jsonl`, 0,75 epocas al paso 1.000). El modelo reporta una tasa de exito de 69,5 en 128 episodios del split `seen` de ALFWorld. Es relevante para quien investigue agentes basados en modelos de lenguaje en entornos textuales y quiera reproducir o comparar el brazo IWM del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo sobre `meta-llama/Llama-3.2-3B-Instruct` |
| Parametros totales | 3.606.752.256 (3,61 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento); contexto nativo de Llama 3.2 3B: no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en bf16; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponibles en la model card (heredados del modelo base Llama 3.2) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Paso de entrenamiento | 1.000 de 5.234 (etapa 2, IL); etapa 1 WM completada (3.719/3.719) |
| Descargas / likes | 32 / 0 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de Llama-3.2-3B-Instruct, un transformer decoder-only de 3,61 mil millones de parametros. El entrenamiento se realizo con LlamaFactory SFT en bf16, con tasa de aprendizaje 1e-5, programacion coseno con 3% de warmup por etapa, AdamW paginado de 8 bits, longitud maxima de 4.096 tokens y semilla 0. El batch efectivo es de 16 filas por paso (una actualizacion de optimizador por paso).

La etapa 1 (`WM.3719.3719`) entrena un modelo del mundo sobre 59.495 filas de pares (estado, accion) -> siguiente observacion, combinando transiciones expertas con la observacion real siguiente y alternativas propuestas por Llama-3.2-3B-Instruct con el resultado devuelto por el entorno real. Se completa 1,00 epoca. La etapa 2 (`IL.1000.5234`) parte de los pesos de la etapa 1 y entrena imitacion de experto sobre 21.335 filas liberadas de `osunlp/early-experience` (`alfworld/expert_sft.jsonl`); el checkpoint publicado es una instantanea en el paso 1.000 de 5.234 (0,75 epocas). El estado del optimizador no se publica; la carpeta `resume/` del repo contiene la configuracion exacta, hashes del dataset y el commit de git.

## Capacidades

- Generacion de texto y razonamiento en el dominio de tareas domesticas textuales de ALFWorld (TextWorld).
- Prediccion de la siguiente observacion dado un estado y una accion (capacidad de world model adquirida en la etapa 1).
- Ejecucion de politicas de agente en entornos textuales de multiples pasos (hasta 50 pasos en la evaluacion).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (heredado del base, pero no verificado tras el ajuste).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidad especial: ninguna adicional documentada (sin vision, audio ni modo de razonamiento explicito).

## Casos de uso

- Investigacion en agentes para entornos textuales: usar el checkpoint como politica de referencia en ALFWorld para comparar brazos experimentales (IWM frente a IL puro) dentro del proyecto `imagined-experience`.
- Reproduccion de experimentos: cargar los pesos en el paso 1.000 y continuar el entrenamiento con la configuracion de `resume/` para validar la curva de exito frente al paso 5.234.
- Evaluacion de world models: utilizar la etapa 1 (transiciones estado+accion -> observacion) para medir la fidelidad de la prediccion de observaciones en tareas de cocina y hogar.
- Generacion de datos sinteticos de trayectorias: el modelo puede proponer acciones alternativas cuyo resultado se contrasta con el entorno real, como se hizo durante el entrenamiento de la etapa 1.
- Estudio de sobreajuste y olvido catastrofico: al ser un full fine-tune de un modelo de 3,6B sobre un dataset pequeno (80.830 filas en total), sirve para analizar la degradacion de capacidades generales frente al base.
- Docencia y prototipado de agentes: por su tamano (3,6B) y su licencia Llama 3.2, es viable ejecutarlo en una GPU de consumo para demostraciones de planificacion en entornos textuales.
- Analisis de politicas de imitacion: comparar el comportamiento del checkpoint intermedio (0,75 epocas) con el modelo final para estudiar la dinamica de aprendizaje de la imitacion.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| ALFWorld (split `seen`) | 128 episodios, semillas 1000+, 50 pasos, temperatura 0,4, pesos en la actualizacion 1.000 de 5.234 | exito 69,5 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas cache KV; en la practica, entre 8 y 10 GB para contexto de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (no se publican cuantizaciones oficiales, habria que generarlas).
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para produccion; una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente en bf16 con contexto de 4.096 tokens.
- Cabe en GPU de consumo: si, en RTX 4090, 3090, 4080 (16 GB) y, con cuantizacion 4 bits, en GPUs de 8 GB como RTX 3060 Ti o RTX 4060.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers (el formato publicado es safetensors; para llama.cpp u Ollama habria que convertir a GGUF).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld (seen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (alfworld_Llama-3.2-3B_IWMrealshared) | 3,61B | 4.096 (entrenamiento) | 69,5 (128 episodios, paso 1.000) | llama3.2 | Hugging Face, publico |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,61B | no disponible en la informacion | no disponible | llama3.2 | Hugging Face, publico |
| Modelos ALFWorld de la literatura (p. ej. ReAct, BUTLER) | variable | variable | no disponible en la informacion | variable | publicaciones y repos |

No se dispone de resultados comparables de otros modelos en ALFWorld dentro de la informacion proporcionada; la comparativa cuantitativa con alternativas queda como no disponible.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 1.000 de 5.234): no representa el modelo final del entrenamiento y su rendimiento puede mejorar o degradar respecto al paso 5.234.
- Entrenado exclusivamente sobre datos de ALFWorld y `early-experience`: es previsible que haya degradado capacidades generales de conversacion, codigo y matematicas del base (olvido catastrofico), aunque no se documenta medicion al respecto.
- Riesgo de alucinacion en la prediccion de observaciones del world model: la etapa 1 mezcla transiciones expertas con alternativas generadas por el propio modelo, lo que puede introducir sesgos en las transiciones aprendidas.
- El resultado de 69,5 se obtuvo con una configuracion concreta (128 episodios, 50 pasos, temperatura 0,4, semillas 1000+); no debe extrapolarse a otras condiciones sin reevaluar.
- Restricciones de licencia: Llama 3.2 Community License, con obligaciones de atribucion ("Built with Llama") y politica de uso aceptable; no es una licencia permisiva tipo Apache o MIT.
- No se publican cuantizaciones ni pesos en GGUF; el despliegue en llama.cpp u Ollama requiere conversion manual.
- El repositorio no incluye el estado del optimizador; la reanudacion exacta del entrenamiento depende de la configuracion en `resume/` y de la version del codigo del commit referenciado.
- No se documentan idiomas soportados tras el ajuste ni evaluaciones de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.1000.5234
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`; archivos `report/DESIGN.md`, `report/DECISIONS.md`, `HF_UPLOAD.md`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de experto: `osunlp/early-experience` (`alfworld/expert_sft.jsonl`)
- Entorno ALFWorld: no se proporciona enlace en la informacion disponible
- Paper: no disponible en la informacion proporcionada

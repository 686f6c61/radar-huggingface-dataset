# patrickamadeus/alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.3500.5234

## Resumen

`patrickamadeus/alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.3500.5234` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` orientado a tareas de agente en el entorno ALFWorld (tareas domesticas de TextWorld). Lo publica el usuario de Hugging Face patrickamadeus como parte del proyecto `imagined-experience` (repositorio en GitHub), en la rama experimental `repro/srreal`, brazo `IWM` sin memoria (`IWMnomem`).

El modelo se entrena en dos etapas secuenciales: primero con 59.495 filas de "world model" que mapean (estado, accion) a la siguiente observacion, combinando transiciones expertas reales con alternativas generadas por el propio Llama-3.2-3B-Instruct sin memoria; despues con 21.335 filas expertas de ALFWorld (`osunlp/early-experience`, `alfworld/expert_sft.jsonl`). Los pesos publicados son una instantanea en el paso 3.500 de un calendario de 5.234 pasos de la segunda etapa (2,62 epocas sobre las filas expertas).

Es relevante porque documenta un resultado concreto de exito del 75,0 % en 128 episodios del split "seen" de ALFWorld, con trazabilidad completa de configuracion, hashes de dataset y commit de git en la carpeta `resume/`. No obstante, se trata de un checkpoint intermedio de un experimento de investigacion, no de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct, ajuste fino completo) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (max length durante el entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bf16) |
| Idiomas soportados | no disponibles (heredados del modelo base, sin documentar en esta ficha) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (tamano del repo: 7,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3.606.752.256 parametros, y se somete a un ajuste fino completo con LlamaFactory SFT: learning rate 1e-5, calendario coseno con un 3 % de warmup por etapa, precision bf16, AdamW 8-bit paginado, longitud maxima de 4.096 tokens y semilla 0. El entrenamiento se organiza en dos etapas encadenadas, donde cada etapa se inicializa desde los pesos de la anterior.

La etapa 1 (`WM.3719.3719`) consume 59.495 filas de world model que relacionan (estado, accion) con la siguiente observacion; combina transiciones expertas con la observacion real siguiente y alternativas propuestas por Llama-3.2-3B-Instruct ejecutando el mismo simulador sin memoria (`MEMOSIM_MEMORY=none`). Se completa 1,00 epoca en 3.719 pasos. La etapa 2 (`IL.3500.5234`) usa 21.335 filas expertas de ALFWorld y alcanza 2,62 epocas en un calendario de 5.234 pasos; los pesos publicados corresponden al paso 3.500, es decir, una instantanea a mitad del calendario. El lote efectivo es de 16 filas por paso (un paso equivale a una actualizacion del optimizador). No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto autoregresiva y razonamiento multi-paso, heredados del modelo base.
- Ejecucion de tareas de agente en entornos tipo ALFWorld: interpretar observaciones, elegir acciones y planificar secuencias de interaccion.
- Modelado de transiciones (estado, accion) -> siguiente observacion gracias a la etapa de world model.
- Seguimiento de instrucciones en formato conversacional (parte de un Instruct).
- Soporte de tool calling y function calling: no disponible explicitamente en la informacion proporcionada (heredado del base, sin verificar).
- Capacidades multilingues: no disponibles (no documentadas en esta ficha).
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Investigacion en agentes LLM para entornos TextWorld: el checkpoint sirve para reproducir el resultado del 75,0 % de exito en el split "seen" de ALFWorld y comparar el brazo `IWMnomem` frente a otras ablaciones del proyecto `imagined-experience`.
- Generacion de datos sinteticos de transiciones: la etapa de world model permite proponer observaciones alternativas a partir de (estado, accion), utiles para aumentar datasets de entornos simulados.
- Evaluacion de politicas de agente multi-paso: con 50 pasos por episodio y temperatura 0,4, el modelo puede usarse como referencia en validaciones con semillas fijas (1000+) al estilo de verl-agent.
- Estudio de ajuste fino secuencial: la ficha documenta un pipeline de dos etapas (world model + imitation learning) con hiperparametros concretos, replicable para otros dominios de texto.
- Linea base para comparativas de SFT en 3B: al derivar de Llama-3.2-3B-Instruct con configuracion conocida, sirve como punto de comparacion en experimentos de agentes con modelos pequenos.
- Prototipado de agentes domesticos simulados: para probar bucles de observacion-accion en tareas de cocina, limpieza u objetos antes de trasladar la politica a un entorno real.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Configuracion |
|---|---|---|---|
| ALFWorld (split seen) | Tasa de exito | 75,0 | 128 episodios, semillas 1000+, 50 pasos, temperatura 0,4, pesos en el paso 3.500 de 5.234 |

No se han publicado mas resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo de pesos, mas cache KV para 4.096 tokens; en la practica, entre 8 y 10 GB en bf16.
- En cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (estimaciones, no documentadas por el autor).
- GPU recomendadas: A100, H100 o L40S para entrenamiento o inferencia por lotes; RTX 4090 o RTX 3090 para inferencia en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16 y en tarjetas de 4-6 GB con cuantizacion 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama (requiere convertir los safetensors a GGUF para los dos ultimos); el formato nativo del repo es safetensors.
- Latencia y throughput estimados: no disponibles; no se proporcionan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (alfworld_Llama-3.2-3B_IWMnomem) | 3,6B | 4.096 (entrenamiento) | 75,0 % exito (128 episodios, seen) | llama3.2 | Hugging Face, checkpoint intermedio |
| meta-llama/Llama-3.2-3B-Instruct | 3,6B | 128K (base) | no disponible | llama3.2 | Hugging Face |
| Modelos de agente ALFWorld de 7B (p. ej. variantes de Llama-2-7B o Mistral-7B ajustadas) | ~7B | variable | no disponible | variable | Hugging Face / GitHub |

La comparativa con alternativas de la misma tarea no esta documentada en la informacion proporcionada; los datos de rendimiento de terceros no disponibles.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 3.500 de 5.234 de la segunda etapa), no el modelo final del calendario de entrenamiento.
- El resultado del 75,0 % proviene de un unico conjunto de 128 episodios del split "seen" con semillas fijas y temperatura 0,4; no hay evaluacion en splits "unseen" ni intervalos de confianza.
- Sesgos conocidos: no disponibles; hereda los del modelo base Llama-3.2-3B-Instruct, no analizados en esta ficha.
- Riesgo de alucinacion: no evaluado; en tareas de agente, las observaciones inventadas pueden degradar la ejecucion.
- Restricciones de licencia: licencia `llama3.2`, con las condiciones de uso de Llama 3.2 (incluye politica de uso aceptable); revisar antes de uso comercial.
- El estado del optimizador no se publica; solo los pesos, la configuracion, los hashes de dataset y el commit en `resume/`.
- No se documentan idiomas soportados ni cuantizaciones probadas; el uso fuera de ALFWorld no esta validado.
- El pipeline no esta declarado en el Hub (`pipeline: no disponible`), lo que puede complicar la carga automatica en algunas herramientas.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.3500.5234
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`, archivos `report/DESIGN.md`, `report/DECISIONS.md`, `HF_UPLOAD.md`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de filas expertas: `osunlp/early-experience` (`alfworld/expert_sft.jsonl`)

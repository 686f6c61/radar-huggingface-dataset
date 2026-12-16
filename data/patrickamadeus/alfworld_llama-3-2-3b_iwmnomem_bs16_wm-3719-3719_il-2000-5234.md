# patrickamadeus/alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.2000.5234

## Resumen

`patrickamadeus/alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.2000.5234` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` orientado a tareas de agente en entornos domésticos simulados del benchmark ALFWorld (TextWorld). Lo publica el usuario de Hugging Face `patrickamadeus` como parte del proyecto de investigacion `imagined-experience` (repositorio en GitHub), dentro de una ablacion denominada `IWMnomem` (imagined world model sin memoria).

El checkpoint corresponde al paso 2.000 de un calendario de 5.234 pasos de la segunda etapa de entrenamiento (etapa de imitacion de experto, `IL`), inicializado desde una primera etapa de modelado de mundo (`WM`) completada en 3.719 pasos sobre 59.495 filas de transiciones (estado, accion) -> siguiente observacion. El modelo tiene 3.606.752.256 parametros y se distribuye en formato safetensors con licencia Llama 3.2.

Su relevancia es acotada pero especifica: sirve como referencia reproducible de un pipeline de SFT en dos etapas (world model + imitation learning) para agentes textuales, con una metrica publicada de exito del 71,1 % en 128 episodios del split `seen` de ALFWorld. No es un modelo de proposito general, sino un artefacto de investigacion con 27 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada durante el entrenamiento SFT) |
| Tipos de cuantizacion | no disponible (el repositorio solo publica pesos safetensors en bf16; no se declaran GGUF ni cuantizaciones) |
| Idiomas soportados | no disponibles (heredados del modelo base, sin declaracion explicita en la model card) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (tamano del repositorio: 7,2 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: transformer decoder-only con atencion por grupos (GQA), RoPE y capas de normalizacion RMSNorm. El ajuste se realizo con LlamaFactory en modalidad SFT de ajuste fino completo, learning rate 1e-5, calendario coseno con un 3 % de warmup por etapa, precision bf16, optimizador paged AdamW de 8 bits, longitud maxima de 4.096 tokens y semilla 0.

El entrenamiento consta de dos etapas encadenadas. La primera (`WM.3719.3719`, completada) entrena un modelo de mundo sobre 59.495 filas de transiciones (estado, accion) -> siguiente observacion, combinando transiciones expertas con observaciones reales y alternativas generadas por Llama-3.2-3B-Instruct en el mismo simulador sin memoria (`MEMOSIM_MEMORY=none`); supone 1,00 epoca. La segunda (`IL.2000.5234`, en curso) entrena sobre 21.335 filas expertas liberadas de `osunlp/early-experience` (`alfworld/expert_sft.jsonl`), con 1,50 epocas sobre ese conjunto en el paso 2.000 de 5.234. El checkpoint publicado es, por tanto, una instantanea intermedia del calendario, no el resultado final. El directorio `resume/` del repositorio contiene la configuracion exacta, hashes del dataset y el commit de git.

## Capacidades

- Generacion de texto en el dominio de tareas domésticas de ALFWorld: interpretar observaciones del entorno y emitir acciones textuales validas.
- Modelado de mundo (etapa 1): predecir la siguiente observacion a partir de un estado y una accion.
- Razonamiento multi-paso orientado a agentes: la evaluacion se realiza con 50 pasos por episodio, lo que implica planificacion secuencial.
- Seguimiento de instrucciones heredado de Llama-3.2-3B-Instruct, aunque el ajuste lo especializa en el dominio ALFWorld.
- Capacidades de tool calling, function calling, vision, audio o modo de razonamiento explicito: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el entrenamiento se realiza sobre datos en ingles (ALFWorld y `expert_sft.jsonl`).

## Casos de uso

- Evaluacion reproducible de agentes textuales en ALFWorld: el modelo puede ejecutarse como politica en el simulador TextWorld con 50 pasos y temperatura 0,4 para reproducir la metrica publicada de 71,1 % de exito en el split `seen`, sirviendo de linea base para comparar variantes de la ablacion `IWMnomem`.
- Investigacion sobre modelado de mundo para agentes: la primera etapa (`WM`) permite estudiar si predecir la siguiente observacion mejora la politica downstream; el checkpoint intermedio del paso 2.000 permite trazar curvas de aprendizaje frente a los 5.234 pasos planificados.
- Generacion de datos sinteticos de transiciones: el modelo puede proponer observaciones alternativas dado un estado y una accion, tal como se hizo en la etapa 1 con `MEMOSIM_MEMORY=none`, para aumentar el conjunto de entrenamiento de otros agentes.
- Aprendizaje por imitacion de trayectorias expertas: util como referencia de SFT sobre `alfworld/expert_sft.jsonl` para comparar hiperparametros (lr 1e-5, warmup 3 %, paged AdamW 8-bit) en tareas de agente.
- Analisis de politicas en entornos parcialmente observables: al no incluir memoria en la ablacion, es adecuado para medir el impacto de la ausencia de memoria en tareas de varios pasos.
- Docencia y prototipado en agentes LLM: con 3.606 millones de parametros cabe en una GPU de consumo en bf16 o cuantizado, lo que facilita experimentos de laboratorio con el simulador ALFWorld.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Condiciones |
|---|---|---|---|
| ALFWorld (`seen`) | Tasa de exito | 71,1 | 128 episodios, semillas 1000+, 50 pasos, temperatura 0,4, pesos del paso 2.000 de 5.234 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo de pesos, mas cache KV y overhead; en la practica, entre 8 y 10 GB con contexto de 4.096 tokens.
- VRAM estimada cuantizado a 8 bits: alrededor de 3,6-4,5 GB; a 4 bits: alrededor de 2-2,5 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para evaluacion a escala con el simulador; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) en bf16 sin problemas, y RTX 4060 Ti 16 GB o similares con cuantizacion.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16 y en tarjetas de 4-6 GB cuantizado.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir los pesos safetensors a GGUF (no se distribuye GGUF en el repositorio); transformers para evaluacion directa con el simulador ALFWorld.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `patrickamadeus/alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.2000.5234` | 3,606 B | 4.096 | 71,1 % exito (`seen`, 128 episodios) | llama3.2 | Hugging Face, 27 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | 3,606 B | 128.000 (declarado por el modelo base) | no disponible | llama3.2 | Hugging Face |
| `osunlp/early-experience` (datos expertos ALFWorld) | no aplica (dataset) | no aplica | no disponible | no disponible | Hugging Face |

No se dispone de resultados de ALFWorld para el modelo base ni para otros ajustes comparables en la informacion proporcionada; la comparativa de rendimiento queda, por tanto, limitada al checkpoint publicado.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 2.000 de 5.234 de la segunda etapa): el rendimiento final tras completar el calendario puede diferir del 71,1 % reportado.
- Dominio muy restringido: el ajuste se realiza exclusivamente sobre ALFWorld y `alfworld/expert_sft.jsonl`; el modelo puede degradar capacidades generales de conversacion, codigo o matematicas respecto al Llama-3.2-3B-Instruct original.
- La metrica de 71,1 % se obtiene sobre 128 episodios del split `seen` con semillas 1000+, 50 pasos y temperatura 0,4; no hay evaluacion en `unseen` ni intervalos de confianza publicados.
- La ablacion `IWMnomem` implica ausencia de memoria; el modelo puede fallar en tareas que requieran recordar observaciones de pasos anteriores.
- Riesgo de alucinacion de acciones u observaciones no validas en el simulador: no se documentan tasas de acciones invalidas.
- Licencia `llama3.2`: uso comercial sujeto a los terminos de la Llama 3.2 Community License (incluye clausulas de atribucion y umbral de usuarios mensuales); conviene revisarla antes de produccion.
- El repositorio no incluye estado del optimizador ni configuracion de reanudacion completa (el autor indica que `resume/` contiene la configuracion, hashes y commit, pero no el estado del optimizador).
- Sin datos declarados de idiomas ni de cuantizaciones disponibles; el soporte multilingue no esta verificado tras el ajuste.
- Repositorio con 0 likes y 27 descargas: no hay evidencia de validacion independiente por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.2000.5234
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de filas expertas: `osunlp/early-experience` (`alfworld/expert_sft.jsonl`)
- Documentacion del proyecto citada en la model card: `report/DESIGN.md`, `report/DECISIONS.md` (D-107, D-108) y `HF_UPLOAD.md` en el repositorio de GitHub
- Referencia del simulador: ALFWorld / TextWorld (benchmark de tareas domesticas)

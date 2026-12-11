# queelius/rpsdg-qwen35-4b-abduct-circuit

## Resumen

RPSDG Qwen3.5-4B — AbductCircuit Champion (`elim_witness_k1`) es un adaptador LoRA de PEFT publicado por el investigador Alexander Richard Towell (usuario `queelius`) sobre el modelo base Qwen/Qwen3.5-4B. No es un modelo completo, sino un ajuste fino de bajo rango (`r=32`, `alpha=64`) entrenado con 472 trazas auto-narradas de "cero alucinacion" generadas por el propio modelo base a partir de testigos compactos de eliminacion de rivales (RPSDG) en la tarea `AbductCircuit`, un banco de diagnostico abductivo de circuitos.

El adaptador forma parte del Estudio 3 del trabajo *Compact Reverse-Process Witnesses Enable Zero-Teacher Self-Improvement Across Symbolic Integration and Abductive Circuit Diagnosis* (DOI de concepto 10.5281/zenodo.24990069). La propuesta metodologica es un esquema de auto-mejora sin profesor ni refuerzo (zero-teacher, zero-RL): el modelo genera sus propias trazas de razonamiento a partir de testigos compactos del proceso inverso y luego se ajusta sobre ellas. El adaptador se distribuye con licencia Apache 2.0 y un peso de repositorio de 0,3 GB, coherente con un adaptador LoRA sobre un modelo de 4B.

La relevancia es fundamentalmente metodologica y de nicho: demuestra que un adaptador pequeno entrenado con unas pocas centenas de trazas auto-generadas puede superar de forma estadisticamente significativa al modelo base y a variantes de STaR o de simulacion de fallo causal en tareas de diagnostico abductivo de circuitos, aunque los valores absolutos de acierto siguen siendo bajos (14,7 % en veredictos de tripletes). No esta pensado como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-4B; atencion lineal, atencion completa y proyecciones MLP adaptadas |
| Parametros totales | no disponible (adaptador LoRA; modelo base de 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B en BF16 y en modo no-thinking. La configuracion LoRA usa rango `r=32`, `alpha=64` y dropout `0.05`, y cubre las 10 proyecciones de atencion lineal, atencion completa y MLP del modelo base. El entrenamiento consistio en 2 epocas con tamano de lote efectivo 16, learning rate coseno de `1.5e-4`, semilla 42 y perdida calculada solo sobre el turno del asistente, lo que se tradujo en 60 pasos de optimizador.

Los datos de entrenamiento son 472 trazas auto-narradas generadas por el propio Qwen3.5-4B a partir de testigos compactos de eliminacion de rivales (RPSDG) sobre la tarea AbductCircuit. El esquema es zero-teacher y zero-RL: no hay modelo profesor ni optimizacion por refuerzo, sino un pipeline de generacion de trazas filtradas por cero alucinacion y ajuste supervisado posterior. El split de desarrollo publico y el verificador independiente de la biblioteca estandar estan disponibles en el dataset `queelius/abduct-circuit`.

## Capacidades

- Diagnostico abductivo de circuitos: identificacion de fallos y verificacion de tripletes (componente, sintoma, causa) en topologias de circuito.
- Generacion de certificados estrictos de fallo (strict certification) a partir de testigos de eliminacion.
- Razonamiento multi-paso sobre evidencia parcial, incluyendo ambiguedad de sensores enmascarados.
- Razonamiento contrafactual (CF Pair) sobre pares de escenarios.
- Generalizacion a topologias no vistas y a grafos de mayor tamano (extrapolacion a 10–12 grupos).
- Capacidades del modelo base Qwen3.5-4B (generacion de texto, codigo, etc.) potencialmente preservadas, aunque no evaluadas en esta ficha.
- Soporte de tool calling / function calling: no disponible (no evaluado).
- Soporte de agentes: no disponible (no evaluado).
- Capacidades multilingues: no disponible (no evaluado).
- Modo thinking: el adaptador se entrena y evalua en modo no-thinking.

## Casos de uso

- Diagnostico automatizado de fallos en circuitos electronicos: el adaptador puede recibir la descripcion de una topologia y sintomas observados y emitir un veredicto de triplete (componente, sintoma, causa), aprovechando su entrenamiento especifico en AbductCircuit.
- Asistencia a ingenieros de fiabilidad en laboratorio: dado un conjunto de lecturas de sensores, el modelo propone hipotesis de fallo y certificados estrictos que el ingeniero puede validar con el verificador independiente del dataset.
- Investigacion en razonamiento abductivo: sirve como linea base reproducible para comparar esquemas de auto-mejora (STaR, simulacion causal, testigos de eliminacion) sobre el mismo modelo base y el mismo banco de tareas.
- Generacion de datos sinteticos de diagnostico: las trazas auto-narradas del pipeline RPSDG pueden reutilizarse para aumentar datasets de entrenamiento en tareas de diagnostico simbolico.
- Educacion tecnica: el modelo puede explicar paso a paso la eliminacion de hipotesis rivales en un circuito, util en entornos de formacion de tecnicos.
- Evaluacion de robustez ante ambiguedad: el adaptador muestra capacidad (8,0 %) en tareas de sensores enmascarados, util para estudiar como se degrada el razonamiento bajo informacion incompleta.
- Integracion en pipelines de CI de hardware: el adaptador puede ejecutarse sobre el modelo base en un paso de verificacion de hipotesis de fallo antes de pruebas fisicas, siempre con validacion humana.

## Benchmarks y rendimiento

Resultados del autor sobre 450 tareas privadas con topologias disjuntas (300 de veredicto de tripletes y 150 de extrapolacion a 10–12 grupos):

| Armada (Qwen3.5-4B) | Train N | Veredicto tripletes (300) | Cert. estricto | Cobertura de pasos factuales | Par CF | Ambiguedad de sensor enmascarado | Triplete exacto | Extrap. 10–12g (150) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base | 0 | 0,0 % | 0,0 % | 4,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % |
| self_forward_k1 | 0 | 0,0 % | 0,0 % | — | 0,0 % | 0,0 % | 0,0 % | 0,0 % |
| label_star_k1 (veredicto STaR) | 512 | 5,7 % | 0,0 % | 16,9 % | 0,0 % | 0,0 % | 0,0 % | 3,3 % |
| causal_trace_k1 (simulacion de fallo real) | 862 | 4,7 % | 0,0 % | 15,3 % | 1,0 % | 0,0 % | 0,0 % | 4,7 % |
| elim_witness_k1 (este adaptador) | 472 | 14,7 % | 2,3 % | 44,0 % | 4,0 % | 8,0 % | 1,0 % | 8,7 % |

Prueba de McNemar exacta pareada sobre tripletes acoplados no vistos: frente a Base p = 1,14 × 10⁻¹³; frente a STaR p = 4,60 × 10⁻⁴; frente a causal trace p = 7,33 × 10⁻⁵. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa unos 0,3 GB; el modelo base Qwen3.5-4B en BF16 requiere aproximadamente 8 GB de VRAM, y en cuantizacion de 8 bits o 4 bits puede reducirse a 4–6 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: A100, H100 o L40S para despliegue en BF16; RTX 4090 o RTX 3090 para inferencia en cuantizacion.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con holgura, y en RTX 3090/4080 con cuantizacion 4–8 bits.
- Opciones de despliegue: PEFT con Transformers (carga del adaptador sobre el modelo base), vLLM con soporte LoRA, TGI con adaptadores, llama.cpp/Ollama si se fusiona el adaptador y se convierte a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en AbductCircuit (veredicto tripletes) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| elim_witness_k1 (este adaptador) | LoRA sobre 4B | no disponible | 14,7 % | apache-2.0 | Hugging Face |
| label_star_k1 (STaR sobre Qwen3.5-4B) | LoRA sobre 4B | no disponible | 5,7 % | no disponible | no disponible |
| causal_trace_k1 (simulacion causal sobre Qwen3.5-4B) | LoRA sobre 4B | no disponible | 4,7 % | no disponible | no disponible |
| Qwen3.5-4B (base) | 4B | no disponible | 0,0 % | no disponible | Hugging Face |

No se dispone de comparativas con modelos de diagnostico de circuitos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Los valores absolutos de rendimiento son bajos: 14,7 % en veredicto de tripletes, 2,3 % en certificado estricto y 1,0 % en triplete exacto; no es apto como sistema autonomo de diagnostico.
- El adaptador esta entrenado exclusivamente en la tarea AbductCircuit y en modo no-thinking; su generalizacion fuera de ese dominio no esta evaluada.
- Riesgo de alucinacion: aunque el pipeline de datos filtra trazas con "cero alucinacion", el modelo base conserva su tendencia a generar pasos plausibles pero incorrectos, como muestra la cobertura de pasos factuales del 44 %.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponibles; el entrenamiento se realizo en un unico dataset en ingles tecnico presumiblemente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3.5-4B, que puede imponer condiciones adicionales.
- Caveat para produccion: el adaptador debe combinarse con el verificador independiente del dataset y con validacion humana; los resultados del autor son sobre un conjunto privado no publico, lo que limita la reproducibilidad externa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/queelius/rpsdg-qwen35-4b-abduct-circuit
- Dataset: https://huggingface.co/datasets/queelius/abduct-circuit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper (DOI de concepto): https://doi.org/10.5281/zenodo.24990069
- ORCID del autor: https://orcid.org/0000-0001-6443-9897

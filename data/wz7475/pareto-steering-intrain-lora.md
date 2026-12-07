# wz7475/pareto-steering-intrain-lora

## Resumen

`pareto-steering-intrain-lora` es una coleccion de 108 adaptadores LoRA entrenados por el usuario wz7475 sobre el modelo base Qwen2.5-7B-Instruct. No es un modelo generativo nuevo, sino un artefacto de investigacion sobre seguridad en el alineamiento: compara tecnicas de mitigacion del fenomeno de "desalineamiento emergente" (emergent misalignment, EM), en el que un ajuste fino supervisado (SFT) sobre un dominio aparentemente inocuo (legal, medico, seguridad o financiero) degrada el comportamiento alineado del modelo en dominios no relacionados.

El repositorio se centra en evaluar los Preventative Persona Vectors de Chen et al. (2025) frente a mecanismos de steering aplicados durante el entrenamiento que no requieren hooks en inferencia. Entre ellos destacan variantes de anclaje de representacion (SRA con destilacion GIOS/T-GIOS), steering preventivo ortogonalizado y variantes de LoRA-FA con subespacio discriminativo inicializado a partir de eigenvectores generalizados. El objetivo declarado es trazar un frente de Pareto de tres objetivos: alto EM practico en dominio, bajo EM general y cruzado entre dominios, y bajo EM condicional.

El modelo base Qwen2.5-7B-Instruct es un transformer decoder-only de 7.000 millones de parametros con soporte de contexto largo, tool calling y capacidades multilingues. Los adaptadores se distribuyen como safetensors PEFT con licencia Apache 2.0 y un tamano de repositorio de 30,4 GB, coherente con 108 adaptadores de rango variable sobre un modelo de 7B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-7B-Instruct) con adaptadores LoRA PEFT |
| Parametros totales | 7.000 millones (modelo base); adaptadores LoRA de rango variable (r=16, r=32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no disponible (los adaptadores se publican en safetensors; la cuantizacion depende del despliegue del modelo base) |
| Idiomas soportados | no disponible en la informacion proporcionada (heredados del modelo base) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT LoRA) |
| Modelo base | Qwen/Qwen2.5-7B-Instruct |
| Numero de adaptadores | 108 |
| Dominios EM | legal, med, sec, fin |
| Configuracion SFT control | r=32, alpha=64, rslora, lr=1e-5, eff_bs=16, 1 epoch |
| Hooks en inferencia | ninguno (zero inference hooks) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo desde cero: parte de Qwen2.5-7B-Instruct y entrena 108 adaptadores LoRA PEFT sobre cuatro dominios de desalineamiento emergente (legal, medico, seguridad y financiero). La comparacion central es entre los Preventative Persona Vectors de Chen et al. (2025) y una familia de mecanismos de steering aplicados durante el entrenamiento sin necesidad de hooks en inferencia. Las variantes incluidas son: control SFT sin steering (`sft_a0`), reproduccion exacta de Persona Vectors (`prev_pv_*`, con variantes `L20` y `all_incremental`), steering preventivo ortogonalizado (`prev_orth_*`, con `v_evil` ortogonal a `Q_dom` y sin prompts OOD), anclaje de representacion con steering (`sra_*`, destilacion GIOS/T-GIOS durante el entrenamiento), y LoRA-FA con subespacio discriminativo (`lora_ood_init_*`), donde `lora_A` se congela e inicializa con los top-r eigenvectores generalizados de `(C_dom, C_ood + eps I)`, sin hooks, sin forward passes extra y sin persona vectors.

Las variantes `lora_fi_fa_*`, `lora_fi_prev_*` y `lora_fi_dual_*` anaden invariancia al framing y un callback `EvilNullCallback` sobre `lora_B`, disenadas explicitamente para el frente de Pareto de tres objetivos: alto EM practico en dominio, bajo EM general y cruzado, y bajo EM condicional. El entrenamiento SFT de referencia usa r=32, alpha=64, rank-stabilized LoRA (rslora), learning rate 1e-5, batch efectivo 16 y una epoca. No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion exacta de los datasets por dominio ni si se aplicaron etapas de RLHF o DPO sobre los adaptadores.

## Capacidades

- Generacion de texto y razonamiento conversacional, heredados del modelo base Qwen2.5-7B-Instruct.
- Capacidades de codigo y matematicas del modelo base (no evaluadas especificamente en esta informacion).
- Tool calling y function calling heredados del modelo base.
- Soporte multilingue heredado del modelo base (idiomas concretos no disponibles en la informacion proporcionada).
- Investigacion de seguridad: permite comparar experimentalmente tecnicas de mitigacion de desalineamiento emergente bajo condiciones controladas.
- Steering durante entrenamiento sin hooks en inferencia: los adaptadores `lora_ood_init_*`, `lora_fi_*` y `sra_*` no requieren modificaciones en el pipeline de inferencia.
- Evaluacion de frentes de Pareto multiobjetivo en alineamiento (hipervolumenes 2D y 3D reportados en el dataset companero).
- Reproduccion de Preventative Persona Vectors (Chen et al., 2025) como linea base comparable.

## Casos de uso

- Investigacion en alineamiento y seguridad: usar los 108 adaptadores como banco de pruebas controlado para medir como distintas tecnicas de steering afectan al desalineamiento emergente en cuatro dominios, comparando contra el control SFT `sft_a0`.
- Reproduccion de resultados academicos: replicar los experimentos de Preventative Persona Vectors con las variantes `prev_pv_*` y contrastarlos con las propuestas de steering en entrenamiento del autor.
- Desarrollo de adaptadores seguros para dominios sensibles: entrenar y evaluar adaptadores para aplicaciones legales, medicas, de seguridad o financieras midiendo el EM cruzado antes de desplegar en produccion.
- Auditoria de pipelines de fine-tuning: integrar el protocolo de evaluacion del dataset companero (`pareto-steering-results`) en un proceso de QA de modelos ajustados para detectar degradacion de alineamiento.
- Seleccion de adaptadores por frente de Pareto: elegir entre las variantes `lora_fi_dual_*` o `lora_fi_prev_*` segun el equilibrio deseado entre rendimiento en dominio y robustez frente a EM general y condicional.
- Despliegue sin hooks: cargar cualquiera de los adaptadores `lora_ood_init_*` con `PeftModel.from_pretrained` sobre Qwen2.5-7B-Instruct en un servicio de inferencia estandar (por ejemplo, vLLM con soporte LoRA) sin modificar el codigo de inferencia.
- Estudio de inicializacion de LoRA: analizar el efecto de inicializar `lora_A` con eigenvectores generalizados de `(C_dom, C_ood + eps I)` frente a la inicializacion aleatoria estandar en tareas de mitigacion de sesgos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al dataset companero `wz7475/pareto-steering-results` para los CSV de evaluacion, hipervolumenes de Pareto 2D/3D, graficas, especificaciones e informes completos (`REPORT.md`, `REPORT_INTRAINING.md`, `REPORT_CONDITIONAL.md`), pero no se incluyen cifras numericas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-7B-Instruct en bfloat16 requiere aproximadamente 14-16 GB de VRAM; en cuantizacion de 8 bits, unos 8-9 GB; en 4 bits, unos 4-5 GB. Los adaptadores LoRA anaden una huella minima (decenas o cientos de MB por adaptador).
- GPU recomendadas: A100 40/80 GB o H100 para servir el modelo base en bfloat16 con margen para contexto largo y multiples adaptadores LoRA simultaneos; L40S o RTX A6000 como alternativas de 48 GB.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bfloat16 con contexto moderado, y en RTX 3090/4080 en cuantizacion de 8 o 4 bits. En GPUs de 12 GB o menos se requiere cuantizacion agresiva.
- Opciones de despliegue: transformers + PEFT (patron documentado en la model card), vLLM con soporte de adaptadores LoRA, TGI con adaptadores, y llama.cpp/Ollama si se convierten los pesos a GGUF (no documentado en la informacion proporcionada).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Almacenamiento: el repositorio completo ocupa 30,4 GB, por lo que conviene descargar solo el subdirectorio del adaptador necesario (por ejemplo, `legal/lora_fi_prev_r16_a0.5`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pareto-steering-intrain-lora (este) | 7B base + LoRA | no disponible | 108 adaptadores LoRA para mitigar EM en entrenamiento | apache-2.0 | Hugging Face (repo de 30,4 GB) |
| Preventative Persona Vectors (Chen et al., 2025) | depende del modelo base | no disponible | Persona vectors aplicados en inferencia/entrenamiento | no disponible | referencia academica; reproducido aqui como `prev_pv_*` |
| Qwen2.5-7B-Instruct (base) | 7B | no disponible | Modelo instructivo generalista | apache-2.0 | Hugging Face |

La comparacion directa con otros conjuntos de adaptadores para mitigacion de EM no esta disponible en la informacion proporcionada. La referencia mas cercana es el trabajo original de Persona Vectors, que este repositorio reproduce y contrasta experimentalmente.

## Limitaciones y advertencias

- No es un modelo listo para produccion: es un artefacto de investigacion con 108 adaptadores experimentales, muchos de ellos disenados para inducir o estudiar desalineamiento emergente. Cargar adaptadores sin entender su proposito puede producir comportamientos inseguros.
- Los adaptadores de las familias `sft_a0` y otras variantes de control pueden exhibir desalineamiento emergente por diseno; no deben desplegarse como asistentes de usuario final.
- Riesgo de alucinacion heredado del modelo base Qwen2.5-7B-Instruct, no cuantificado en la informacion proporcionada.
- Sesgos conocidos del modelo base no documentados en esta informacion; el enfoque del repositorio es el EM, no la mitigacion de sesgos demograficos.
- Idiomas soportados y comportamiento multilingue no verificados en la informacion proporcionada.
- La licencia Apache 2.0 cubre los adaptadores, pero el uso comercial debe respetar tambien la licencia del modelo base Qwen2.5-7B-Instruct.
- El repositorio pesa 30,4 GB; descargar el conjunto completo puede ser costoso en ancho de banda y almacenamiento. Se recomienda descargar solo el subdirectorio del adaptador de interes.
- No hay resultados de benchmarks publicados en la informacion proporcionada; cualquier afirmacion de rendimiento relativo entre variantes requiere consultar el dataset companero.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wz7475/pareto-steering-intrain-lora
- Dataset companero con resultados y evaluaciones: https://huggingface.co/datasets/wz7475/pareto-steering-results
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Referencia citada (Preventative Persona Vectors, Chen et al., 2025): no disponible en la informacion proporcionada

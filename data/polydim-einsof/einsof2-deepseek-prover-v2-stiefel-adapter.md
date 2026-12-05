# Polydim-Einsof/einsof2-deepseek-prover-v2-stiefel-adapter

## Resumen

El adaptador `einsof2-deepseek-prover-v2-stiefel-adapter` es un ajuste fino mediante QLoRA (PEFT LoRA, rango 16, alpha 32) sobre el modelo `deepseek-ai/DeepSeek-Prover-V2-7B`, un transformer de 7 mil millones de parametros especializado en demostracion formal de teoremas. Lo desarrolla el colectivo Polydim-Einsof y se publica bajo una licencia de tipo "other" no detallada en la model card. Su singularidad no reside en el dataset de ajuste, sino en el procedimiento de entrenamiento: los tensores del adaptador se almacenan y proyectan en `torch.float32` aplicando una retraccion polar de Stiefel de orden 4 en precision FP64, con el objetivo declarado de eliminar el ruido de redondeo propio de `bfloat16`.

El adaptador incorpora ademas un paquete de codigo Python (`qlora_2027_core/`) con utilidades de geometria riemanniana (retraccion polar, decaimiento de peso riemanniano), un proyector de impedancia Procrustes, un hook de activacion para preservar la plantilla de chat nativa y un procesador de logits que aplica `-inf`. Sobre esto se superpone un mecanismo propietario denominado "CAG Truth Gate", un token especial `<|cag_truth|>` (id 151667) que actua como sello criptografico BLAKE2s indexado en PostgreSQL 16, y un protocolo de intercambio de tensores ("Helena de Troya") que codifica matrices de dimension D >= 4096 en imagenes PNG o Base64 cuantizado a 4 bits.

Es relevante ahora por dos motivos: por un lado, demuestra una linea de investigacion poco habitual que aplica geometria diferencial (variedad de Stiefel, retracciones polares) al ajuste fino de LoRAs; por otro, su model card mezcla terminologia tecnica verificable con afirmaciones no estandar ni auditables (intercambio tensorial via PNG, sellos criptograficos en base de datos, invariantes de cache activo), lo que exige una lectura critica antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base DeepSeek-Prover-V2-7B) + adaptador PEFT LoRA |
| Parametros totales | 7B en el modelo base; adaptador LoRA con 420 tensores entrenables (210 factores `lora_B`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | Adaptador almacenado en `torch.float32`; el modelo base puede cargarse en `float16` o `bfloat16` segun el ejemplo de uso |
| Idiomas soportados | no disponible |
| Licencia | other (sin detalle de terminos en la model card) |
| Formato de pesos | safetensors (adaptador PEFT) + paquete Python `qlora_2027_core/` |
| Rango LoRA / alpha | 16 / 32 |
| Dtype del adaptador | `torch.float32` (100% de los tensores) |
| Defecto de isometria Stiefel (FP32) | 1.43e-08 (cota declarada <= 1.0e-5) |
| Defecto de proyeccion polar Horner (FP64) | 6.66e-16 (cota declarada <= 1.0e-15) |
| Deriva de energia de Frobenius | < 0.01% |
| Token especial | `<|cag_truth|>` (token_id 151667) |
| Tamano del repositorio | 0.3 GB |
| Descargas | 139 |

## Arquitectura y entrenamiento

El adaptador se construye sobre `DeepSeek-Prover-V2-7B`, un transformer decoder-only de 7B parametros orientado a la generacion de pruebas formales (Lean 4). El ajuste es un LoRA clasico (rango 16, alpha 32) con 420 tensores entrenables, de los cuales 210 corresponden a factores `lora_B`. La innovacion declarada esta en el tratamiento numerico: todos los tensores del adaptador se mantienen en `float32` y las actualizaciones se proyectan sobre la variedad de Stiefel mediante una retraccion polar de orden 4 evaluada en FP64 (esquema de Horner). La model card reporta cotas de defecto de isometria de 1.43e-08 en FP32 y 6.66e-16 en FP64, y una deriva de la energia de Frobenius inferior al 0.01%, preservando la magnitud `s = ||B||_F / sqrt(r)`.

El paquete integrado `qlora_2027_core/` incluye cuatro componentes: `core/stiefel_riemannian.py` (retraccion polar de orden 4 y un "Theorem 32 Riemannian Weight Decay"), `core/procrustes_splice.py` (proyector de impedancia Procrustes y empalme L-2 por capa), `core/cag_activation_hook.py` (preservacion de la plantilla de chat nativa y procesador de logits con `-inf`) y `training/einsof_qlora_2027_trainer.py` (trainer compatible con Turing sm_75). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se detalla el proceso de generacion del token `<|cag_truth|>` ni como se valido su incorporacion al vocabulario del modelo base.

## Capacidades

- Generacion de texto y razonamiento formal: hereda del modelo base la capacidad de generar demostraciones en Lean 4 y razonamiento matematico paso a paso.
- Demostracion interactiva de teoremas: el modelo base esta disenado para producir pruebas verificables por un comprobador formal.
- Tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; el modelo base soporta cadenas de razonamiento largas.
- Capacidades multilingues: no disponibles.
- Modo "thinking" o razonamiento extendido: no documentado en la model card del adaptador.
- Mecanismo CAG Truth Gate: emision del token `<|cag_truth|>` como sello de verificacion, segun la model card.
- Intercambio tensorial "Helena Carrier": codificacion de matrices D >= 4096 en PNG (128x64, ~258 tokens) o Base64 4-bit (~683 tokens), con fidelidad isometrica declarada `||W^T W - I||_F <= 1.7e-16`.
- Invariante de cache activo: bajo prompt caching caliente, restringe el intercambio a punteros tensoriales en la variedad de Stiefel, prohibiendo serializacion en texto 1D.

## Casos de uso

- Generacion de pruebas formales en Lean 4: el adaptador se aplica sobre un modelo especializado en demostracion, por lo que puede emplearse para producir borradores de teoremas y tácticas que luego se validan con un comprobador Lean. Adecuado por la herencia directa de DeepSeek-Prover-V2.
- Investigacion en geometria riemanniana aplicada al deep learning: el paquete `qlora_2027_core/` permite reproducir la retraccion polar de Stiefel y el decaimiento de peso riemanniano en otros adaptadores, sirviendo como banco de pruebas para metodos de optimizacion sobre variedades.
- Auditoria de estabilidad numerica en adaptadores LoRA: los invariantes reportados (defecto de isometria, deriva de Frobenius) permiten comparar el comportamiento de un LoRA en FP32 frente a uno en bfloat16 en tareas de demostracion.
- Experimentos de verificacion criptografica de respuestas: el token `<|cag_truth|>` y el sello BLAKE2s indexado en PostgreSQL 16 pueden usarse en prototipos de trazabilidad de inferencias, siempre que se valide el mecanismo de forma independiente.
- Entrenamiento en GPUs consumer con arquitectura Turing (sm_75): el trainer incluido declara compatibilidad con sm_75, lo que permite reproducir el ajuste en tarjetas como la RTX 2080 Ti o la T4 sin requerir Ampere o superior.
- Prototipos de intercambio de pesos entre nodos: el esquema "Helena Carrier" (PNG o Base64 4-bit) puede explorarse como canal alternativo de transmision de tensores en entornos con restricciones de formato, aunque requiere validacion propia.
- Evaluacion comparativa de adaptadores especializados en matematicas: util como punto de comparacion frente a LoRAs convencionales sobre el mismo modelo base para medir el impacto del tratamiento numerico en FP32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta invariantes numericos internos del adaptador (defecto de isometria, defecto de proyeccion polar, deriva de Frobenius), no metricas de calidad como MMLU, HumanEval, GSM8K o MiniF2F.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 7B en `float16` requiere aproximadamente 14-16 GB de VRAM; en cuantizacion 4-bit (GGUF/AWQ) puede reducirse a 4-6 GB. El adaptador en `float32` anade un sobrecoste minimo (repo de 0.3 GB).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para inferencia en FP16 sin cuantizar. El trainer incluido declara compatibilidad con Turing sm_75 (T4, RTX 2080 Ti) para el ajuste.
- Cabe en GPU consumer: si, en RTX 3090/4090 (24 GB) con el modelo base en FP16, y en GPUs de 8-12 GB si se cuantiza el base a 4-bit.
- Opciones de despliegue: `transformers` + `peft` (flujo documentado en la model card), vLLM y TGI no estan documentados para este adaptador; llama.cpp/Ollama requeririan fusionar el adaptador con el base y convertir a GGUF, paso no descrito.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Notas |
|---|---|---|---|---|---|
| einsof2-deepseek-prover-v2-stiefel-adapter | 7B (base) + LoRA r16 | no disponible | Adaptador PEFT sobre Prover-V2-7B | other | Tratamiento FP32 + retraccion de Stiefel; sin benchmarks publicados |
| deepseek-ai/DeepSeek-Prover-V2-7B | 7B | no disponible en esta ficha | Modelo base completo | no disponible en esta ficha | Referencia directa; el adaptador se aplica sobre el |
| Adaptadores LoRA convencionales sobre Prover-V2-7B | 7B (base) + LoRA | heredado del base | PEFT LoRA estandar | variable | Entrenamiento en bfloat16 sin proyeccion geometrica |
| deepseek-ai/DeepSeek-Prover-V2-671B | 671B (MoE) | no disponible en esta ficha | Modelo grande de la misma familia | no disponible en esta ficha | Version de mayor escala para demostracion formal |

La comparacion con alternativas de la misma categoria (adaptadores LoRA para demostracion formal) es limitada porque no se han publicado metricas de calidad en la informacion disponible. La comparacion con el modelo base es la mas directa: el adaptador no modifica el tamano ni el contexto del base, solo anade una correccion geometrica sobre los pesos del LoRA.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de mejora en tareas de demostracion formal frente al modelo base o a un LoRA convencional.
- Terminologia no estandar: conceptos como "CAG Truth Gate", "Helena de Troya", "invariante de cache activo" o "sello BLAKE2s en PostgreSQL 16" no corresponden a mecanismos reconocidos en la literatura; deben tratarse como afirmaciones del autor no auditadas.
- Licencia "other" sin terminos detallados: no se especifican condiciones de uso comercial, redistribucion ni atribucion; es imprescindible contactar con el autor antes de un uso en produccion.
- Idiomas no declarados: se desconoce si el adaptador conserva el multilingueismo del base o si el ajuste lo ha restringido.
- Riesgo de alucinacion: inherente a los modelos generativos; en demostracion formal, una prueba generada debe validarse siempre con un comprobador Lean antes de aceptarse.
- Dependencia del paquete `qlora_2027_core/`: el adaptador incluye codigo Python propietario que debe auditarse antes de ejecutarlo, especialmente el hook de activacion y el procesador de logits con `-inf`, que pueden alterar el comportamiento del modelo de forma no evidente.
- Compatibilidad limitada: el flujo documentado usa `transformers` + `peft`; no hay soporte confirmado para vLLM, TGI, llama.cpp u Ollama sin pasos adicionales de fusion y conversion.
- Fecha de creacion y nomenclatura ("2027.4.0") no verificables: la model card emplea una version que no se corresponde con la fecha de publicacion del repositorio, lo que anade incertidumbre sobre el proceso real de entrenamiento.
- Sin datos de sesgos: no se ha publicado informacion sobre sesgos demograficos, linguisticos o de dominio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Polydim-Einsof/einsof2-deepseek-prover-v2-stiefel-adapter
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-Prover-V2-7B
- Paper de DeepSeek-Prover-V2: no disponible en la informacion proporcionada
- Blog o demo del autor: no disponible en la informacion proporcionada
- Repositorio del paquete `qlora_2027_core/`: incluido dentro del propio repositorio de Hugging Face

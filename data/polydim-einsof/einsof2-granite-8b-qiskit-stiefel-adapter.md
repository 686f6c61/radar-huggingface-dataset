# Polydim-Einsof/einsof2-granite-8b-qiskit-stiefel-adapter

## Resumen

El adaptador `einsof2-granite-8b-qiskit-stiefel-adapter` es un LoRA PEFT entrenado con QLoRA sobre el modelo base `Qiskit/granite-3.3-8b-qiskit`, una variante del modelo Granite 3.3 de 8.000 millones de parámetros ajustada por el equipo de Qiskit para tareas de computación cuántica. Lo publica el usuario Polydim-Einsof bajo licencia Apache 2.0 y su interés técnico principal reside en el método de entrenamiento: retracción polar de Stiefel de orden 4 en FP64 y almacenamiento de todos los tensores del adaptador en `torch.float32`, con el objetivo declarado de eliminar el suelo de redondeo del `bfloat16`.

El adaptador tiene rango 16 y alpha 32, con 560 tensores entrenables de los cuales 280 son factores de proyección `lora_B`. El autor reporta un defecto máximo de isometría de Stiefel de 6,44e-08 en FP32 y un defecto de proyección polar de Horner de 6,66e-16 en FP64, métricas que apuntan a mantener la ortogonalidad de los factores LoRA durante el entrenamiento. El repositorio incluye además un paquete Python (`qlora_2027_core/`) con módulos de retracción riemanniana, proyector de impedancia de Procrustes, hook de activación CAG y un trainer compatible con GPUs de arquitectura Turing sm_75.

La model card introduce elementos no convencionales, como un supuesto "Protocolo Helena de Troya" para el intercambio de tensores encapsulados en imágenes PNG o Base64 y una "puerta de verdad CAG" con el token especial `<|cag_truth|>` (token_id 151667). Estos componentes no forman parte del modelo base Granite ni de la librería PEFT estándar, por lo que deben tratarse con cautela: la información pública disponible no permite verificar su funcionamiento ni su relevancia práctica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only `Qiskit/granite-3.3-8b-qiskit` |
| Parametros totales | 8.000 millones (modelo base); adaptador: rango 16, 560 tensores entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Granite 3.3) |
| Tipos de cuantizacion | Adaptador almacenado en `torch.float32`; entrenamiento QLoRA; el modelo base admite las cuantizaciones habituales de Granite (no especificadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT), libreria `peft` |

## Arquitectura y entrenamiento

El adaptador se construye sobre un transformer decoder-only de la familia Granite, en su variante de 8.000 millones de parámetros publicada por Qiskit. La contribución del adaptador es exclusivamente de ajuste fino: LoRA con rango 16 y alpha 32, entrenado con QLoRA y almacenado íntegramente en `torch.float32` para evitar la pérdida de precisión asociada al `bfloat16`. El autor describe el uso de una retracción polar de Stiefel de orden 4 implementada en FP64, con un defecto de proyección de Horner de 6,66e-16, y una deriva de energía de adaptación de Frobenius inferior al 0,01 %, preservando la norma `s = ||B||_F / sqrt(r)`.

El repositorio incluye el paquete `qlora_2027_core/`, con módulos para la retracción riemanniana y el decaimiento de pesos riemanniano (denominado "Theorem 32"), un proyector de impedancia de Procrustes con empalme de capa L-2, un hook de activación CAG que preserva la plantilla de chat nativa y aplica un procesador de logits con `-inf`, y un trainer compatible con GPUs Turing sm_75. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Granite 3.3 de 8B.
- Razonamiento y código: el modelo base Qiskit/granite-3.3-8b-qiskit está orientado a tareas de computación cuántica, aunque la información disponible no detalla capacidades específicas del adaptador.
- Soporte de tool calling y function calling: no confirmado en la información disponible para este adaptador.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información disponible.
- Capacidades multilingües: no disponibles.
- Token especial `<|cag_truth|>` (token_id 151667) para una supuesta "puerta de verdad de mundo cerrado" de 1 token, según la model card.
- Soporte declarado para intercambio de tensores encapsulados en PNG o Base64 ("Helena Carrier Support"), sin verificación independiente disponible.

## Casos de uso

- Investigación en métodos de ajuste fino con restricciones geométricas: el adaptador sirve como referencia reproducible para estudiar retracciones de Stiefel y su efecto en la ortogonalidad de los factores LoRA, gracias a las métricas de defecto reportadas.
- Experimentación con precisión FP32 en adaptadores LoRA: útil para equipos que quieran evaluar si el almacenamiento en `float32` del adaptador mejora la estabilidad numérica frente a `bfloat16` en tareas sensibles.
- Fine-tuning sobre dominios técnicos especializados: al partir de un modelo base ajustado por Qiskit, puede emplearse como punto de partida para tareas de asistencia en computación cuántica, siempre que se valide el comportamiento real del adaptador.
- Reproducción de pipelines QLoRA en hardware Turing: el trainer incluido declara compatibilidad con sm_75, lo que permite experimentar en GPUs como la RTX 2080 Ti o la T4 sin migrar a arquitecturas más recientes.
- Estudio de técnicas de proyección de Procrustes para empalme de capas: el módulo `procrustes_splice.py` puede reutilizarse en experimentos de alineación de representaciones entre capas.
- Docencia y formación en geometría riemanniana aplicada al aprendizaje profundo: los módulos de retracción polar y decaimiento riemanniano sirven como material didáctico con métricas numéricas concretas.
- Evaluación crítica de model cards: el repositorio es un caso de estudio sobre afirmaciones técnicas no verificadas y sobre cómo separar componentes estándar (PEFT LoRA) de añadidos no convencionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base en FP16: aproximadamente 16 GB; en cuantización 8-bit, en torno a 9-10 GB; en 4-bit, alrededor de 5-6 GB (estimaciones habituales para un modelo de 8B, no confirmadas por el autor).
- El adaptador en sí ocupa unos 0,5 GB en el repositorio, almacenado en `torch.float32`.
- GPUs recomendadas: A100, H100 o L40S para inferencia en FP16 con contexto largo; RTX 4090 (24 GB) suficiente para FP16 en configuraciones moderadas.
- Cabe en GPU de consumo: sí, en RTX 3090, RTX 4090 o RTX 4080 con cuantización 4-bit u 8-bit; el trainer incluido declara compatibilidad con Turing sm_75 (RTX 2080 Ti, T4).
- Opciones de despliegue: `transformers` + `peft` (flujo documentado en la model card), y potencialmente vLLM, TGI o llama.cpp si se fusionan los pesos del adaptador con el modelo base (no documentado por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| einsof2-granite-8b-qiskit-stiefel-adapter | 8B (base) + LoRA r16 | no disponible | Apache 2.0 | safetensors (PEFT) | Adaptador con retracción de Stiefel en FP32 |
| Qiskit/granite-3.3-8b-qiskit | 8B | no disponible | Apache 2.0 (heredada de Granite) | safetensors | Modelo base sin adaptador |
| Adaptadores LoRA estándar sobre Granite 3.3 8B | 8B (base) + LoRA | no disponible | Apache 2.0 | safetensors (PEFT) | Entrenamiento QLoRA convencional sin proyección de Stiefel |
| IBM Granite 3.3 8B (original) | 8B | 128K (según documentación de IBM, no confirmado aquí) | Apache 2.0 | safetensors, GGUF | Modelo generalista de IBM |

## Limitaciones y advertencias

- La model card incluye componentes no convencionales ("Protocolo Helena de Troya", "CAG Truth Gate", "PMTP Trojan Horse") cuya funcionalidad no está verificada de forma independiente y que no forman parte de PEFT ni del modelo base.
- El uso del token `<|cag_truth|>` (token_id 151667) requiere que el tokenizador del modelo base lo reconozca; no se confirma en la información disponible que exista en el vocabulario original de Granite.
- No se especifican idiomas soportados, composición del dataset de entrenamiento ni número de tokens, lo que impide evaluar sesgos y cobertura lingüística.
- Riesgo de alucinación inherente al modelo base Granite 3.3 de 8B; el adaptador no documenta mitigaciones específicas.
- Las afirmaciones sobre fidelidad isométrica (`||W^T W - I||_F <= 1.7e-16`) y sobre el sello criptográfico BLAKE2s indexado en PostgreSQL 16 no son reproducibles con la información pública disponible.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación de calidad del adaptador desaconseja su uso en producción sin validación previa.
- El repositorio tiene 147 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y escasa validación por parte de la comunidad.
- El adaptador está almacenado en `float32`, lo que duplica el espacio frente a `bfloat16` y puede afectar al rendimiento en inferencia si no se convierte.

## Enlaces

- Hugging Face: https://huggingface.co/Polydim-Einsof/einsof2-granite-8b-qiskit-stiefel-adapter
- Modelo base: https://huggingface.co/Qiskit/granite-3.3-8b-qiskit
- Librería PEFT: https://github.com/huggingface/peft
- Documentación de Granite de IBM: no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada

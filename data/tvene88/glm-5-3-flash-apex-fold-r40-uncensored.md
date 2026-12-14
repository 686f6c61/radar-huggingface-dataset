# Tvene88/GLM-5.3-Flash-APEX-FOLD-R40-Uncensored

## Resumen

GLM-5.3-Flash-APEX-FOLD-R40-Uncensored es una versión cuantizada y con los mecanismos de rechazo eliminados (abliterated) del modelo GLM-5.3-Flash de Z.ai, publicada por el usuario Tvene88. El modelo parte del checkpoint FP8 de dealignai, al que se le ha aplicado un proceso de eliminación de refusals, y sobre el que se ha ejecutado la técnica APEX-FOLD de compresión con poda de expertos y codificación trellis (QTIP) para reducir el peso a 86,76 GB decimales y permitir su ejecución en una única GPU de 32 GB mediante streaming de expertos desde RAM del host.

Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) de solo texto, con 10.174 expertos retenidos en el tronco tras la poda, routers fusionados en bf16 y una mezcla de cuantización que combina 3 bits en la proyección down y en 128 filas de las proyecciones gate y up, con 2 bits trellis en el resto de pesos enrutados, lo que da un ancho efectivo de aproximadamente 2,386 bits por peso enrutado. El contexto nativo alcanza los 524.288 tokens conjuntos, verificado con una prueba de 524.287 tokens de prompt y un token generado.

Su relevancia radica en que demuestra que un MoE de gran tamaño puede desplegarse en hardware de consumo de gama alta (RTX 5090) sacrificando fidelidad de distribución frente al profesor FP8 (KL medio de 0,08125 nats en R4.0) a cambio de una reducción de huella de memoria drástica. La licencia es MIT, lo que facilita su uso comercial, aunque el modelo hereda el comportamiento sin filtros del checkpoint base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, con poda de expertos y codificacion trellis QTIP |
| Parametros totales | no disponible (peso ejecutable de 86,76 GB decimales; 10.174 expertos retenidos en el tronco) |
| Parametros activos | no disponible |
| Longitud de contexto | 524.288 tokens (limite conjunto prompt + generacion, verificado) |
| Tipos de cuantizacion | Mezcla: 3 bits en down projection y 128 filas de gate/up; 2 bits trellis en el resto de pesos enrutados; ancho efectivo ~2,386 bits por peso enrutado; backbone compartido en FP8; routers en bf16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors y slabs propietarios (`layer_*_qtip_hyb_r40.slab` + manifiestos JSON), backbone `GLM53-backbone-r34h/`, `merged_routers_bf16.pt`, `fold_manifest.json` |

## Arquitectura y entrenamiento

El modelo es un MoE derivado de GLM-5.3-Flash (Z.ai) a través del checkpoint FP8 de dealignai al que se le eliminó el comportamiento de rechazo. Sobre esa base, APEX-FOLD R4.0 aplica una poda de expertos (W16 en R3.9, retenida en R4.0) que conserva 10.174 expertos del tronco con su máscara, router y orden originales. La compresión usa codificación trellis basada en QTIP (paper arXiv:2406.11235), con una asignación de bits no uniforme: la proyección down completa y 128 filas de las proyecciones gate y up se codifican a 3 bits, mientras que el resto de pesos enrutados mantienen 2 bits trellis. El resultado es un ancho efectivo de aproximadamente 2,386 bits por peso enrutado.

El runtime lee el formato de slabs personalizado y hace streaming de los expertos comprimidos desde la RAM del host por PCIe hacia un pool de expertos en VRAM. La evaluación reportada mide fidelidad de distribución frente al profesor FP8 (KL medio de prompt de 0,08125 nats en R4.0 frente a 0,10910 nats en R3.9) y rendimiento de decodificación en condiciones locales. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en un único turno y en conversaciones multi-turno, con ventana de contexto de hasta 524.288 tokens.
- Razonamiento de varios pasos y continuaciones largas, con recall verificado en torno a 262K tokens en tres sondas.
- Generación de código: HumanEval 8/8 en las pruebas puntuales reportadas.
- Matemáticas: GSM8K 28/32 en R4.0 (30/32 en R3.9).
- Soporte de tool calling / function calling, verificado en pruebas de humo.
- Continuación con caché y reinicio en frío, verificados en pruebas de humo.
- Modo de solo texto: no hay visión ni audio.
- Sin filtros de rechazo heredados del checkpoint base (comportamiento abliterated).

## Casos de uso

- Asistente de código en local: el modelo puede generar y completar código con 8/8 en HumanEval y soporte de tool calling, integrándose en un flujo de desarrollo que corre sobre una RTX 5090 con 32 GB de VRAM y 128 GB de RAM.
- Análisis de documentos extensos: con 524.288 tokens de contexto conjunto y recall verificado en torno a 262K, es adecuado para resumir o consultar contratos, informes o bases de código de gran tamaño en una sola pasada.
- Agentes multi-paso con herramientas: el soporte de function calling y la ventana larga permiten cadenas de razonamiento con llamadas a APIs externas sin perder el hilo de la conversación.
- Generación de texto sin restricciones editoriales: para aplicaciones de ficción, guiones o contenido creativo donde los guardrails estándar resultan limitantes, el modelo responde sin los rechazos del checkpoint original.
- Evaluación de técnicas de compresión: como referencia reproducible para investigadores que comparan fidelidad KL frente a un profesor FP8 y throughput en decodificación bajo presupuestos de VRAM concretos (16,25 GiB y 12 GiB de pool de expertos).
- Despliegue en estación de trabajo única: el runtime personalizado permite servir el modelo en Windows 11 con una sola GPU consumer de gama alta, evitando clústeres multi-GPU para prototipado.
- Fine-tuning o destilación sobre un modelo sin refusals: la licencia MIT y el formato de slabs permiten experimentar con adaptaciones posteriores, siempre que se asuma la responsabilidad sobre las salidas.

## Benchmarks y rendimiento

| Medicion | R3.9 W16 | R4.0 |
|---|---:|---:|
| KL medio de prompt frente al profesor FP8 | 0,10910 nats | 0,08125 nats |
| Decodificacion natural mediana, pool de 16,25 GiB | 21,837 tok/s | 18,540 tok/s |
| Decodificacion con continuacion fija mediana, pool de 16,25 GiB | 21,017 tok/s | 17,933 tok/s |
| Decodificacion natural mediana, pool de 12 GiB | 19,790 tok/s | 16,775 tok/s |
| Decodificacion con continuacion fija mediana, pool de 12 GiB | 19,142 tok/s | 16,357 tok/s |
| HumanEval (spot check) | 8/8 | 8/8 |
| GSM8K (spot check) | 30/32 | 28/32 |

La reducción media pareada de KL en un holdout de 24 prompts fue de 0,02785 nats, con intervalo bootstrap pareado al 95 % de 0,01315 a 0,04343 nats. Estas cifras miden fidelidad de distribución frente al profesor FP8, no precisión de tareas; la evidencia de precisión proviene de pruebas puntuales más pequeñas. Una prueba nativa separada alcanzó el límite conjunto de 524.288 tokens (524.287 de prompt y uno generado) y el recall en torno a 262K superó las tres sondas.

## Requisitos de hardware

- VRAM: el perfil probado usa una RTX 5090 con 32 GiB de VRAM, un pool de expertos en GPU de 16,25 GiB y unos 71,12 GiB de pesos de expertos registrados en RAM del host. También se reportan mediciones con un pool de 12 GiB.
- RAM del sistema: 128 GB en la estación de trabajo de referencia; el streaming de expertos desde host RAM por PCIe es parte del diseño.
- GPU recomendadas: RTX 5090 (32 GiB) como perfil validado. No se reportan pruebas en A100, H100 ni otras GPU.
- GPU de consumo: sí cabe en una RTX 5090 con 32 GiB; no se confirma compatibilidad con GPU de menos VRAM.
- Despliegue: runtime Python/CUDA personalizado (`serve_r40.py`) desde el repositorio GitHub del autor. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Caché KV: 8 bits en el perfil probado; MTP desactivado.
- Latencia y throughput: decodificación mediana de 18,540 tok/s (natural) y 17,933 tok/s (continuación fija) con pool de 16,25 GiB; 16,775 y 16,357 tok/s con pool de 12 GiB, en solicitudes únicas con prompts cortos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-APEX-FOLD-R40-Uncensored (R4.0) | 86,76 GB de pesos; 10.174 expertos retenidos | 524.288 tokens | KL 0,08125 nats; 18,540 tok/s; HumanEval 8/8; GSM8K 28/32 | MIT | Hugging Face (Tvene88), runtime propio |
| GLM-5.3-Flash-APEX-FOLD R3.9 W16 | 10.174 expertos retenidos, 2 bits trellis | no disponible en la informacion | KL 0,10910 nats; 21,837 tok/s; GSM8K 30/32 | MIT | Rama `r39` del mismo repositorio |
| dealignai/GLM-5.3-Flash-UNCENSORED-FP8 | no disponible | no disponible | no disponible | MIT | Hugging Face (dealignai) |
| zai-org/GLM-5.3-Flash | no disponible | no disponible | no disponible | no disponible | Hugging Face (zai-org) |

No se dispone de datos de benchmarks de los modelos base en la información proporcionada, por lo que la comparativa se limita a las variantes de la misma familia.

## Limitaciones y advertencias

- Modelo abliterated: los mecanismos de rechazo del checkpoint original han sido eliminados, por lo que puede producir contenido que el modelo base rechazaría. El autor no ha medido tasas de rechazo y declara que la responsabilidad de uso recae en el usuario.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad ni de tasas de alucinación; las pruebas de precisión son puntuales (HumanEval 8/8, GSM8K 28/32) y no constituyen una evaluación exhaustiva.
- Fidelidad limitada: la cuantización a ~2,386 bits efectivos introduce una divergencia de distribución frente al profesor FP8 (KL medio de 0,08125 nats), con posibles degradaciones en tareas sensibles a precisión numérica.
- Contexto: aunque el límite conjunto es de 524.288 tokens, el recall solo se verificó en torno a 262K tokens; el rendimiento más allá de esa marca no está caracterizado.
- Idiomas: no se especifican los idiomas soportados en la información disponible.
- Restricciones de licencia: MIT permite uso comercial, pero el comportamiento sin filtros puede incumplir políticas de plataformas o normativa aplicable según el caso de uso.
- Hardware: requiere un runtime personalizado y un perfil de memoria muy concreto (32 GiB de VRAM más 128 GB de RAM); no hay soporte documentado para frameworks estándar de inferencia.
- Formato propietario: los pesos usan slabs y manifiestos propietarios, lo que dificulta su integración en pipelines que esperen safetensors o GGUF estándar.
- Estabilidad del repositorio: el autor mantiene varias ramas (`main`, `r40-889`, `r39`) con formatos distintos; es necesario usar el runtime correspondiente a la rama descargada.

## Enlaces

- Hugging Face: https://huggingface.co/Tvene88/GLM-5.3-Flash-APEX-FOLD-R40-Uncensored
- Checkpoint base FP8: https://huggingface.co/dealignai/GLM-5.3-Flash-UNCENSORED-FP8
- Modelo original: https://huggingface.co/zai-org/GLM-5.3-Flash
- Paper QTIP: https://arxiv.org/abs/2406.11235
- Repositorio del runtime: https://github.com/Tvene88/glm53-flash-apex-fold
- Instrucciones R4.0: https://github.com/Tvene88/glm53-flash-apex-fold/tree/main/runtime/r40
- Notas de la release R4.0: https://github.com/Tvene88/glm53-flash-apex-fold/releases/tag/r40-889
- Rama R3.9: https://huggingface.co/Tvene88/GLM-5.3-Flash-APEX-FOLD-R40-Uncensored/tree/r39

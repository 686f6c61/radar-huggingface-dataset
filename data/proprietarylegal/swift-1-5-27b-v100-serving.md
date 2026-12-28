# ProprietaryLegal/swift-1.5-27b-v100-serving

## Resumen

Swift 1.5 (familia Qwen3.8-27B) es un fine-tune de Qwen3.8-27B desarrollado por UkisAI y empaquetado por PLI Labs (brazo de investigación abierto de Proprietary Legal Intelligence) como receta de despliegue optimizada para tarjetas NVIDIA V100 (arquitectura Volta, SM70) en configuraciones de 4 GPU con tensor parallel 4. El repositorio no contiene pesos propios: contiene un instalador, un perfil de lanzamiento para vLLM (wheel 1Cat-vLLM 1.5.1), ajustes de potencia y reloj, y mediciones comparativas frente al build NVFP4 estándar de Qwen3.8-27B.

El modelo base es un transformer de 27.000 millones de parámetros orientado a generación de texto y específicamente ajustado para redacción jurídica en el ámbito de derecho de familia. La relevancia actual radica en la combinación de cuantización NVFP4 (MLP en NVFP4, atención en FP8) con decodificación especulativa mediante el drafter DFlash2, lo que permite servir un modelo de 27B en hardware Volta de 32 GB por tarjeta —arquitectura que las versiones recientes de CUDA y los drivers ya no soportan— manteniéndose en el ecosistema Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8-27B), exportación ModelOpt de precisión mixta: MLP en NVFP4, atención en FP8 |
| Parametros totales | 27.000 millones (27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible de forma explícita; se han medido prompts de hasta ~96.000 tokens |
| Tipos de cuantizacion | NVFP4 (MLP) + FP8 (atención) en exportación ModelOpt; build de referencia Qwen3.8-27B en NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos del modelo y del drafter descargados desde Hugging Face (formato exacto no disponible); servidor vLLM |

## Arquitectura y entrenamiento

Swift 1.5 es un fine-tune de Qwen3.8-27B realizado por UkisAI. La receta de PLI Labs emplea una exportación oficial de ModelOpt de precisión mixta: las capas MLP se cuantizan en NVFP4 y la atención en FP8, cargadas a través de los caminos SM70 TurboMind de 1Cat-vLLM sin conversión previa. El despliegue utiliza tensor parallel 4 sobre cuatro V100-SXM2-32GB conectadas por malla NVLink completa dentro de una sola placa SXM2.

Como aceleración de inferencia se emplea decodificación especulativa con el drafter incoai/Qwen3.8-27B-DFlash2 (revisión `dedf8df6`), junto con el modelo ukisai/Swift-1.5-Qwen3.8-27b-NVFP4 (revisión `25482027`). No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se han publicado innovaciones arquitectónicas adicionales más allá de la cuantización mixta y la decodificación especulativa.

## Capacidades

- Generación de texto en el dominio jurídico, con fine-tune orientado a redacción de borradores legales (se evaluó con seis borradores de derecho de familia contra documentos presentados por el abogado).
- Razonamiento y redacción de documentos extensos: se han medido prompts de hasta ~96.000 tokens.
- Generación de texto en modo de finalización simple (prompt único, una petición a la vez en las mediciones).
- Servicio compatible con API OpenAI (`/v1/chat/completions`) mediante vLLM.
- Aceleración mediante decodificación especulativa con DFlash2 y rutas SM70 TurboMind de 1Cat-vLLM.
- Modo de razonamiento: la model card menciona que Swift empleó 50 % menos de tiempo de razonamiento y 52 % menos tokens de finalización en la evaluación ciega, pero no detalla un modo de thinking explícito ni etiquetas think.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Visión o audio: no disponible.

## Casos de uso

- Redacción de borradores legales de derecho de familia: el modelo se evaluó específicamente en esta tarea frente a documentos presentados por el abogado, con menor consumo de tokens y menor tiempo de razonamiento que la alternativa Qwen3.8-27B.
- Atención de consultas legales con contexto largo: gracias a los prompts de ~96.000 tokens medidos, puede recibir expedientes extensos y mantener coherencia en documentos largos.
- Despliegue en parques de GPU V100 existentes: permite servir un modelo de 27B en hardware Volta SM70 que las versiones actuales de CUDA y drivers ya no soportan, alargando la vida útil de infraestructura ya instalada.
- Evaluación comparativa de recetas de cuantización: el repositorio incluye un baseline Qwen3.8-27B-QUASAR-NVFP4 descargable para A/B con argumentos de lanzamiento idénticos.
- Servicio legal interno en una placa SXM2 con NVLink: el perfil de lanzamiento está pensado para una sola placa de cuatro V100 con tensor parallel 4, sin tráfico PCIe entre placas.
- Generación de borradores en pipelines de revisión humana: el modelo combina con flujos de trabajo por etapas con validación y revisión de abogado, dado el enfoque de PLI Labs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). Sí se han publicado mediciones de inferencia bajo condiciones declaradas:

| Medicion (octubre 2026, una peticion a la vez) | Valor |
|---|---:|
| Escritura tras prompt de ~12K tokens | 247,7 tok/s |
| Escritura tras prompt de ~96K tokens | 203,5 tok/s |
| Primer token tras prompt de ~96K tokens | 41,6 s |

Estas cifras se obtuvieron con cuatro V100-SXM2-32GB a 180 W y 1.477 MHz, con prompts sintéticos. En la evaluación ciega con seis borradores de derecho de familia, Swift obtuvo cuatro empates y dos victorias frente a Qwen, con un 52 % menos de tokens de finalización y un 50 % menos de tiempo de razonamiento. En las cuatro tareas con las que ambos modelos usaron cuatro V100, el tiempo de ruta crítica de Swift fue entre un 34 % y un 59 % más corto (media 49 %); Swift operaba con límites de potencia y reloj más altos. En contexto corto (~12K tokens), Swift decodificó a 247,7 tok/s frente a 247,9 tok/s de Qwen.

## Requisitos de hardware

- VRAM: cuatro GPUs V100-SXM2-32GB (128 GB totales) para tensor parallel 4.
- GPU recomendadas: NVIDIA V100-SXM2-32GB, en una sola placa SXM2 con NVLink completo; no se debe replicar entre placas con vLLM (el tráfico entre placas es PCIe).
- GPU de consumo: no cabe en GPU de consumo; la receta requiere cuatro V100 en placa SXM2.
- Driver: rama 570 (570.124.06 o posterior) o rama 580 (probado 580.173.02); la rama 590 y posteriores ya no soportan V100.
- Entorno: Linux x86_64, CPython 3.12, GLIBC ≥ 2.38, CUDA 12.8 toolkit (nvcc) y compilador C++; CUDA 13 no compila para V100.
- Disco: ~50 GB libres en instalación limpia; el wheel y 23 archivos (modelo y drafter) ocupan unos 26 GB más dependencias.
- Opciones de despliegue: 1Cat-vLLM 1.5.1 (wheel de la release v1.5.1 de 1CatRT, commit `589a5d1e1a9ea7c42d533eed724a7d67c5f1779d`), con scripts de instalación y lanzamiento propios; no se mencionan llama.cpp, Ollama ni TGI.
- Arranque: ~3,5 minutos de compilación y arranque; ~2 minutos de reinicio con caché caliente.
- Latencia y throughput: 247,7 tok/s en contexto de ~12K y 203,5 tok/s en ~96K; primer token 41,6 s tras prompt de ~96K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Acceso |
|---|---|---|---|---|---|
| Swift 1.5 (Qwen3.8-27B) | 27B | no disponible | 247,7 tok/s (12K); 203,5 tok/s (96K); 4 empates y 2 victorias en evaluación ciega | Apache 2.0 | Pesos: ukisai/Swift-1.5-Qwen3.8-27b-NVFP4; receta en PLI Labs |
| Qwen3.8-27B (QUASAR-NVFP4) | 27B | no disponible | 247,9 tok/s (12K); mismo stack de comparación | no disponible | QUASAR-QAT/Qwen3.8-27B-QUASAR-NVFP4 (revisión `15d2e47bffe5d8ad23928879f8f7d2f74909e259`) |
| Qwen3.8-27B (base, familia) | 27B | no disponible | no disponible fuera de la comparación | no disponible | Referencia de familia mencionada en la model card |

## Limitaciones y advertencias

- Las mediciones se hicieron con prompts sintéticos y una petición a la vez; no representan carga concurrente ni producción real.
- El instalador, la lista de versiones y la elección de placa se añadieron el 24 y el 25 de diciembre de 2026 y no han sido precedidos de un arranque verificado en las tarjetas, según la propia model card.
- La cuantización NVFP4/FP8 y la decodificación especulativa pueden degradar la calidad frente a pesos en punto flotante; no se reportan métricas de calidad de benchmark.
- El fine-tune está especializado en redacción jurídica (derecho de familia), por lo que su comportamiento en dominios generales puede ser inferior al del modelo base.
- No hay información disponible sobre idiomas soportados, tool calling, uso en agentes ni alucinación específica del modelo.
- El modelo base y los pesos de Qwen3.8-27B no indican licencia en la información proporcionada; la receta de despliegue es Apache 2.0, pero el uso comercial de los pesos debe comprobarse aparte.
- Restricciones de hardware: solo funciona en V100 con driver de rama 570 o 580 y CUDA 12.8; las ramas posteriores y CUDA 13 no son compatibles.
- El despliegue no debe replicarse entre placas con vLLM; el trayecto entre placas es PCIe y penaliza el rendimiento.

## Enlaces

- Repositorio de la receta: https://huggingface.co/ProprietaryLegal/swift-1.5-27b-v100-serving
- GitHub del instalador: https://github.com/ProprietaryLegal/swift-1.5-v100
- Pesos del modelo: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b-NVFP4
- Drafter DFlash2: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Baseline Qwen: https://huggingface.co/QUASAR-QAT/Qwen3.8-27B-QUASAR-NVFP4
- Release 1Cat-vLLM 1.5.1: https://github.com/1CatAI/1CatRT/releases/tag/v1.5.1
- PLI Labs: https://proprietarylegal.ai/labs.html
- Proprietary Legal Intelligence: https://proprietarylegal.ai
- CUDA 12.8.1 para Linux: https://developer.download.nvidia.com/compute/cuda/12.8.1/local_installers/cuda_12.8.1_570.124.06_linux.run
- Detalles de comparación: https://github.com/ProprietaryLegal/swift-1.5-v100/blob/main/COMPARISON.md (ruta relativa referenciada en la model card como COMPARISON.md)

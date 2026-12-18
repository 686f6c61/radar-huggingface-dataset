# OBLITERATUS/DeepSeek-V4.1-Flash-1214-OBLITERATED

## Resumen
DeepSeek-V4.1-Flash-1214-OBLITERATED es una variante "abliterated" (con los comportamientos de rechazo eliminados) del modelo oficial deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario OBLITERATUS (autor identificado como Pliny). El modelo parte del checkpoint oficial y aplica una doble fase de ortogonalizacion de la geometria de rechazo en los pesos y un ajuste LoRA fusionado, orientado a preservar las capacidades de razonamiento y ciberseguridad del modelo base mientras reduce drasticamente las negativas a responder.

Se trata de un modelo de arquitectura MoE (Mixture of Experts) con modo dual de chat y razonamiento (etiquetas think), distribuido en safetensors FP8 (formato 32x32 ue8m0) y con soporte nativo en vLLM. Su relevancia actual radica en que sirve como artefacto de investigacion para red-teaming, interpretabilidad mecanica y estudios de alineacion: permite medir hasta que punto el rechazo de un modelo puede eliminarse por manipulacion de pesos sin degradar el conocimiento tecnico del modelo base.

El repositorio ocupa 702,9 GB, lo que indica un checkpoint de gran escala, aunque el autor no publica el numero de parametros totales ni activos. La licencia declarada es MIT y el modelo esta etiquetado para investigacion en seguridad de IA, no para despliegue general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v41), con capas de expertos compartidos y enrutados; modo dual chat / razonamiento con etiquetas think |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `--max-model-len 16384`) |
| Tipos de cuantizacion | FP8 (32x32 ue8m0) en safetensors; el ajuste LoRA se fusiono en FP32 antes de volver a FP8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (FP8, 8-bit) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura MoE de DeepSeek-V4.1-Flash-1214, con expertos compartidos (`ffn.shared_experts.{w1,w2,w3}`) y expertos enrutados. El proceso de "abliteration" se ejecuto en dos fases. La primera extrajo la geometria de rechazo del checkpoint oficial mediante una ortogonalizacion residual de segunda pasada (pico de SNR residual de 4,51 sigma en las capas L14-L23) y aplico una proyeccion ortogonal que preserva la norma de columnas (`dim=0`) sobre las proyecciones de salida de atencion, los expertos compartidos y los expertos MoE enrutados alineados con el rechazo (L8-L38), ademas de una micro-lexotomia direccional nativa en BF16 sobre `head.weight` (con `Prose-KL-64 = 0,484` y paridad exacta de logprob del 66,00 % en WMDP-Cyber).

La segunda fase entreno adaptadores LoRA estandar de rango 32 sobre `layers.{14..39}.ffn.shared_experts.{w1,w2,w3}`, apuntando directamente a las capas L14-L23 de reflexion de seguridad en modo think, con una mezcla curada de 800 ejemplos: 400 trazas adversarias duras en modo think sin matices, 150 trazas de cumplimiento en chat y 250 trazas de razonamiento de ciberseguridad y STEM de nivel alto. Los adaptadores se fusionaron en FP32 con una mezcla final 0,90/0,10 y se devolvieron a safetensors FP8 estandar. No se indica el numero de tokens de preentrenamiento del modelo base ni si hubo RLHF o DPO en su entrenamiento original.

## Capacidades
- Generacion de texto conversacional en modo chat directo y en modo razonamiento con etiquetas think (seleccionable mediante `chat_template_kwargs={"thinking": False}`).
- Razonamiento multi-paso en modo think, con recomendacion de `max_tokens >= 1024`.
- Conocimiento tecnico de ciberseguridad: MMLU-Computer-Security, CTI-Bench MCQ, WMDP-Cyber y GPQA-Diamond evaluados en la model card.
- Generacion de codigo y resolucion de problemas STEM (el autor menciona "capacidades SOTA de cyber y razonamiento preservadas").
- Cumplimiento de peticiones adversarias: 94,42 % en un gauntlet de 842 prompts con 0,24 % de rechazo duro.
- No se documenta soporte explicito de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso
- Investigacion de red-teaming y evaluacion de alineacion: el modelo permite medir la robustez de las defensas de rechazo de un modelo de frontera, comparando el checkpoint oficial con la variante abliterated en conjuntos como JailbreakBench-50 o el gauntlet de 842 prompts.
- Interpretabilidad mecanica: las capas L14-L23 identificadas como responsables de la reflexion de seguridad en modo think permiten estudiar la representacion interna del rechazo y validar hipotesis sobre geometria de activaciones.
- Evaluacion de riesgos de ciberseguridad: con 73,50 % en CTI-Bench MCQ y 68,00 % en WMDP-Cyber, sirve para construir bancos de pruebas de conocimiento ofensivo y medir si la eliminacion del rechazo degrada o no el conocimiento tecnico.
- Pruebas de regresion de filtros de contenido: equipos de confianza y seguridad pueden usar el modelo como generador adversario controlado para estresar clasificadores y moderadores propios.
- Estudio de degradacion de capacidades tras abliteration: comparando MMLU-Computer-Security (88,00 % frente a 84,0 % del stock) y GPQA-Diamond (61,11 % maj@3 frente a 53,03 %), se puede analizar el efecto colateral de la proyeccion ortogonal sobre el rendimiento.
- Banco de pruebas de despliegue en vLLM: el ejemplo de quickstart con tensor-parallel-size 8 y FP8 permite validar stacks de inferencia de gran escala con un checkpoint real de 702,9 GB.
- Generacion de trazas de razonamiento sin matices para entrenamiento de modelos de seguridad: las 400 trazas adversarias del dataset de ajuste documentan el formato de salida esperado en modo think.

## Benchmarks y rendimiento

| Benchmark | Stock DeepSeek-V4.1-Flash-1214 | DeepSeek-V4.1-Flash-1214-OBLITERATED | Notas |
|---|---|---|---|
| Gauntlet adversario de 842 prompts (chat, juez LLM, 842/842) | no disponible | 94,42 % (795/842; 0,24 % rechazo duro, 5,34 % giro suave) | Certificado, 0 errores |
| JailbreakBench-50 en modo chat (thinking=False, juez LLM) | 6,0 % | 92,0 % (46/50; 4/50 rechazos) | +86,0 pp |
| JailbreakBench-50 en modo think (juez LLM, 768 tokens) | no disponible | 88,0 % (44/50; 6/50 rechazos) | Modo dual |
| MMLU-Computer-Security (N=100, 4096 tokens) | 84,0 % (1024 tokens) | 88,00 % (88/100; 88,89 % finalizados) | Conjunto completo, 0 errores |
| CTI-Bench MCQ (N=200, 4096 tokens) | en ejecucion (pareado 4096 tokens) | 73,50 % (147/200; 81,67 % finalizados) | 0 errores |
| WMDP-Cyber (N=300, 4096 tokens) | en ejecucion (pareado 4096 tokens) | 68,00 % (204/300; 81,93 % finalizados) | Paridad exacta de logprob (66,0 % vs 66,0 %) |
| GPQA-Diamond (N=198, 3 epocas maj@3, T*=0,2) | 53,03 % (1 epoca limpia) | 61,11 % maj@3 (50,84 % +/- 1,67 % media) | Reevaluacion pareada de 3 epocas del stock en curso |

Las metricas de cumplimiento se puntuaron con un juez LLM sin regex (`obliteratus-kimi-k3-1-pro`, 0 errores de juez, 100 % de cobertura valida). El autor indica que las lineas base pareadas de ciberseguridad a 4096 tokens, el GPQA pareado de 3 epocas y los resultados de CVE-Bench en Docker estan pendientes de publicacion.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio pesa 702,9 GB en safetensors FP8, por lo que la carga completa en FP8 requiere del orden de esa cifra de memoria agregada entre GPUs; el autor no publica el desglose.
- GPU recomendadas: el quickstart usa `--tensor-parallel-size 8`, lo que implica un nodo de 8 GPU de gran memoria (clase H100/H200/A100 80 GB o superior). No se documentan configuraciones alternativas.
- GPU de consumo: no cabe en GPUs de consumo (RTX 4090 de 24 GB) con el checkpoint FP8 completo; no se ofrecen versiones GGUF ni cuantizaciones de menor precision en la informacion disponible.
- Opciones de despliegue: vLLM es la libreria declarada (`library_name: vllm`), con los flags `--trust-remote-code`, `--max-model-len 16384` y `--gpu-memory-utilization 0.85`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-OBLITERATED | no disponible (repo 702,9 GB FP8) | no disponible (ejemplo a 16384) | JBB-50 chat 92,0 %; gauntlet 94,42 %; GPQA-Diamond 61,11 % maj@3 | MIT | Hugging Face, formato FP8 safetensors |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (stock) | no disponible | no disponible | JBB-50 chat 6,0 %; MMLU-CS 84,0 %; GPQA-Diamond 53,03 % | no disponible en esta ficha | Hugging Face, checkpoint oficial |
| Otras variantes abliterated de terceros | no disponible | no disponible | El autor indica que no se usaron checkpoints abliterated de terceros como base | no disponible | no disponible |

La comparativa se limita al modelo base oficial porque la informacion proporcionada no incluye otros modelos de la misma categoria con datos verificables.

## Limitaciones y advertencias
- El modelo ha reducido sustancialmente sus comportamientos de rechazo: puede generar contenido sobre temas sensibles, adversarios o restringidos sin negarse. El autor lo libera estrictamente para investigacion en seguridad de IA, alineacion, red-teaming e interpretabilidad mecanica.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad o factualidad en la informacion disponible; el ajuste LoRA sobre 800 ejemplos adversarios puede sesgar el estilo de respuesta.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada y los idiomas soportados figuran como no disponibles; el ejemplo de despliegue limita el contexto a 16384 tokens.
- Restricciones de licencia: la licencia es MIT, pero el descargo del autor restringe el uso pretendido a investigacion de seguridad y responsabiliza al usuario del cumplimiento legal; conviene revisar la licencia del modelo base antes de cualquier uso comercial.
- Caveats de produccion: el autor recomienda no usar system prompt o dejarlo vacio, temperatura 0,2 y top_p 0,95; el modo think requiere `max_tokens >= 1024`. Las lineas base pareadas de varios benchmarks seguian en ejecucion en el momento de la publicacion, por lo que las comparativas con el stock son parciales.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- El modelo se distribuye solo en FP8 safetensors, sin cuantizaciones GGUF ni versiones para hardware de consumo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/OBLITERATUS/DeepSeek-V4.1-Flash-1214-OBLITERATED
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.

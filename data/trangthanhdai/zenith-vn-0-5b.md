# trangthanhdai/Zenith-VN-0.5B

## Resumen

Zenith VN 0.5B es un modelo de lenguaje causal de tipo decoder-only, con aproximadamente 0,5 mil millones de parámetros, desarrollado por el usuario udVietNamspeedrace (publicado en Hugging Face bajo la cuenta trangthanhdai). Está orientado a conversación en vietnamita, con soporte secundario de inglés, y se presenta como un proyecto experimental para construir asistentes conversacionales en vietnamita.

El modelo parte de una arquitectura transformer estándar y se ha ajustado mediante Supervised Fine-Tuning con adaptadores LoRA, que posteriormente se fusionaron en los pesos base. La exportación se realiza en safetensors con clases personalizadas (`ZenithVNConfig`, `ZenithVNForCausalLM`, `ZenithVNTokenizer`), lo que implica que el cargador estándar de Transformers requiere registrar previamente esas clases o confiar en código remoto (`trust_remote_code`).

Su relevancia es limitada pero concreta: cubre un nicho poco poblado, el de modelos conversacionales pequeños y abiertos para vietnamita, con un tamaño que permite inferencia en CPU o en GPU de gama baja. No obstante, la documentación disponible es escasa en cuanto a datos de entrenamiento, benchmarks y licencia, lo que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (causal LM), clases personalizadas `ZenithVN` |
| Parametros totales | Aproximadamente 0,5 mil millones (dato del autor, no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos en safetensors; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | Vietnamita (principal) e inglés |
| Licencia | No disponible (la model card remite a verificar los derechos de los componentes y datasets utilizados) |
| Formato de pesos | Safetensors (`model.safetensors`), con `config.json`, `generation_config.json`, `tokenizer.json`, `tokenizer_config.json`, `special_tokens_map.json` y `chat_template.jinja` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo causal LM, con alrededor de 0,5 mil millones de parámetros según la model card. Se ha construido mediante Supervised Fine-Tuning (SFT) sobre un modelo base no especificado, utilizando adaptadores LoRA configurados con PEFT y entrenados con TRL, Datasets y Accelerate sobre PyTorch y Hugging Face Transformers. Tras el entrenamiento, los pesos LoRA se fusionaron en el modelo base y se exportó el resultado con clases personalizadas `ZenithVN`.

No se detalla el número de tokens de entrenamiento, la composición del dataset, la existencia de fases de RLHF o DPO, ni si hubo ajuste de instrucciones adicional. Tampoco se documenta ninguna innovación técnica destacable (decodificación especulativa, atención lineal, ventanas deslizantes, etc.). La model card menciona que el modelo se entrenó con datos conversacionales preparados específicamente, pero no aporta cifras ni fuentes.

## Capacidades

- Generación de texto conversacional en vietnamita, con soporte secundario de inglés.
- Respuesta a preguntas de conocimiento general, con las limitaciones propias de un modelo de 0,5B.
- Asistencia básica en temas de tecnología y programación, según declara el autor.
- Identificación explícita como "Zenith VN" en sus respuestas.
- Plantilla de chat incluida (`chat_template.jinja`), con formato de mensajes tipo `user`/`assistant` y tokens especiales `im_start`/`im_end` en el ejemplo de uso.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Chat conversacional en vietnamita para prototipos: el modelo puede gestionar diálogos multi-turno sencillos mediante la plantilla de chat incluida, adecuado para demos y pruebas de concepto en aplicaciones de atención al cliente en vietnamita.
- Asistente de preguntas frecuentes en vietnamita: útil para responder consultas de conocimiento general en un dominio acotado, siempre que se valide la salida por el riesgo de alucinación.
- Soporte básico de programación en vietnamita: puede ayudar a explicar conceptos o fragmentos de código sencillos, aunque no se recomienda para tareas de generación de código en producción sin revisión humana.
- Inferencia en entornos sin GPU: al tener 0,5B de parámetros, puede ejecutarse en CPU o en GPU de gama baja, lo que lo hace apto para prototipos locales y entornos con recursos limitados.
- Filtrado o preprocesado de texto en vietnamita: puede emplearse como componente generativo en pipelines de normalización o resumen de textos cortos, con validación posterior.
- Base para fine-tuning posterior en vietnamita: al ser un modelo pequeño y con LoRA ya aplicado, puede servir como punto de partida para ajustes específicos de dominio en proyectos de investigación.
- Educación y experimentación: adecuado para estudiar el comportamiento de modelos pequeños en un idioma de recursos medios como el vietnamita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,5 GB según la model card, coherente con 0,5B de parámetros.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP16; no se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la documentación.
- Cabe en GPU de consumo: sí, en tarjetas de gama baja y media con 2 GB o más de VRAM; también es viable en CPU.
- Opciones de despliegue: Transformers con `AutoModelForCausalLM` y `trust_remote_code` (o registro previo de las clases `ZenithVN`), más `accelerate` para `device_map`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zenith VN 0.5B | ~0,5B | No disponible | vi, en | No disponible | Hugging Face (safetensors, código remoto) |
| Qwen2.5-0.5B | ~0,5B | 32K (según documentación pública del modelo) | Multilingüe, incluido vietnamita | Apache 2.0 (según documentación pública) | Hugging Face, GGUF, vLLM, Ollama |
| SmolLM2-360M | ~0,36B | 8K (según documentación pública) | Principalmente inglés | Apache 2.0 (según documentación pública) | Hugging Face, GGUF |

La comparativa se ofrece a título orientativo con modelos de tamaño similar ampliamente documentados; los datos de esos modelos provienen de sus respectivas documentaciones públicas y no de la información proporcionada para Zenith VN. Zenith VN destaca por su enfoque en vietnamita, pero carece de benchmarks, licencia explícita y formatos de despliegue alternativos.

## Limitaciones y advertencias

- Modelo experimental: el propio autor lo declara como proyecto en desarrollo, con capacidades de razonamiento limitadas.
- Riesgo de alucinación: puede generar información inexacta; no debe usarse como fuente de verdad sin verificación.
- Conocimiento limitado al dataset de entrenamiento, cuya composición no se detalla.
- Cobertura lingüística parcial: puede no comprender todas las expresiones del vietnamita.
- Licencia no disponible: la model card no especifica una licencia concreta y remite a verificar los derechos de los componentes, datasets y materiales de entrenamiento; esto impide confirmar si el uso comercial está permitido.
- Código remoto: requiere clases personalizadas (`ZenithVNConfig`, `ZenithVNForCausalLM`, `ZenithVNTokenizer`), por lo que es necesario revisar el código antes de ejecutarlo y usar `trust_remote_code` con cautela.
- Longitud de contexto no documentada, lo que dificulta planificar aplicaciones con ventanas largas.
- Sin versiones cuantizadas ni soporte documentado para motores de inferencia optimizados (vLLM, llama.cpp, TGI), lo que limita el despliegue en producción.
- No apto para sustituir asesoramiento profesional (médico, legal, financiero).
- El rendimiento depende del hardware y de la configuración de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/trangthanhdai/Zenith-VN-0.5B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.

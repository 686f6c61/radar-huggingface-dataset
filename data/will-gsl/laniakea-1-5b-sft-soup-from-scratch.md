# WILL-GSL/Laniakea-1.5B-SFT-Soup-from-scratch

## Resumen
Laniakea-1.5B-SFT-Soup-from-scratch es un modelo de generacion de texto en ingles y chino de 1.513.627.776 parametros (~1,51 B) publicado por WILL-GSL. No es un ajuste fino de un modelo externo: todas las pesos proceden de un entrenamiento pre-entrenamiento realizado desde inicializacion aleatoria con 45,8 B de tokens y un tokenizador BPE propio de 65.536 tokens. Sobre esa base cruda (snapshot de 233.000 pasos) se aplico un SFT denominado SFT-10.2 y, posteriormente, una combinacion lineal de pesos (weight soup) de cinco brazos especializados y un brazo refinado con DPO.

El checkpoint publicado corresponde a la mezcla de pesos con identificador interno `v38_soup_v28_replace`, que pondera 0,40 para SFT-10.2, 0,12 para cada uno de los brazos V31 knowledge, V31 format, V32 agent+code, V33-DPO2 y V28 English. El modelo emplea el diseno `Qwen3ForCausalLM` envuelto en una configuracion propia (`model_type: laniakea`) que requiere `trust_remote_code=True`, y no incorpora pesos ni ajustes de Qwen.

Su relevancia es fundamentalmente metodologica: documenta de forma auditable un pipeline completo de pre-entrenamiento desde cero en hardware modesto (2 x A800 80 GB), con decisiones de limpieza de datos SFT y evaluacion detalladas. El autor lo declara explicitamente como una vista previa de investigacion con capacidad "modesta", sin red-teaming de seguridad ni RLHF sobre la mezcla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA, SwiGLU, RoPE, QK-norm, RMSNorm y embeddings atados (layout `Qwen3ForCausalLM` bajo `LaniakeaForCausalLM`, `model_type: laniakea`) |
| Parametros totales | 1.513.627.776 (~1,51 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en safetensors, presumiblemente en BF16/FP16) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 3,0 GB) |

Otros datos arquitectonicos: `d_model=2304`, 28 capas, 16 cabezas de atencion y 4 cabezas KV (GQA), dimension intermedia SwiGLU de 5120. Tokenizador BPE propio de 65.536 tokens.

## Arquitectura y entrenamiento
El modelo es un Transformer decoder-only de 1,51 B de parametros, sin mecanismos MoE ni SSM, con atencion por grupos de consultas (16 cabezas de atencion y 4 KV), SwiGLU, RoPE, normalizacion QK, RMSNorm y embeddings atados. El pre-entrenamiento partio de inicializacion aleatoria y se ejecuto sobre 2 x A800 80 GB a unos 21,6 mil tokens por segundo, acumulando 45,8 B de tokens: un snapshot de 33,33 B en el paso 169.500 mas una continuacion de 12,5 B en diciembre (v8h-v8i17 y una cola de annealing fija6), hasta llegar a la base cruda de 233.000 pasos. Antes del SFT el modelo es un modelo de continuacion: imita texto pero no sigue instrucciones de forma fiable.

Sobre esa base cruda se aplico SFT-10.2 con 307.680 filas, 248.182 prompts unicos y 52,4 M de tokens tras eliminar ruido de seguridad/empatia, contaminacion de persona/nombre, prompts obsoletos y elementos de replay casi duplicados. El entrenamiento uso 6.000 pasos empaquetados (menos de una epoca), batch 2 y secuencia 2048, mascara de bloque, lr 1e-6, warmup 100 y sin reemplazo, con perdida final de 1,9589. Los brazos V31 (conocimiento y formato), V32 (agente y codigo), V33-DPO2 (traduccion zh-en refinada con DPO) y V28 (ingles) se combinaron linealmente con SFT-10.2 sin entrenamiento posterior sobre la mezcla. No se mencionan tecnicas como decodificacion especulativa ni atencion lineal.

## Capacidades
- Generacion de texto en chino e ingles, con continuacion y respuesta a instrucciones tras el SFT.
- Conocimiento factual general (brazo V31 knowledge con peso 0,12).
- Formato de instrucciones, control de formato de salida y razonamiento aritmetico/calculo (brazo V31 format y experimentos GSM/CoT).
- Llamadas a herramientas (tool calling) y generacion de codigo (brazo V32 agent+code con peso 0,12); el autor indica que la mezcla mejora el comportamiento de herramientas respecto a SFT-10.2.
- Traduccion bidireccional chino-ingles (brazo V33-DPO2 refinado con DPO, peso 0,12).
- Competencia especifica en ingles (brazo V28 English, peso 0,12).
- Escritura creativa, seguridad y empatia procedentes de datos medidos en la mezcla de SFT-10.2.
- No se reportan capacidades de vision, audio, modo "thinking" ni razonamiento agente multi-paso avanzado; las etiquetas think no aparecen en la informacion disponible.

## Casos de uso
- Experimentacion de investigacion reproducible: servir como linea base transparente de un modelo pre-entrenado desde cero con datos, tokenizador y receta auditables, util para comparar metodos de SFT y fusion de pesos en un entorno controlado de 1,5 B.
- Prototipado de asistentes conversacionales ligeros en entornos on-premise con poca VRAM, para preguntas y respuestas de dominio general en espanol no cubierto, pero si en chino e ingles, con avisos de calidad.
- Generacion y completado de texto en ingles y chino en aplicaciones de bajo riesgo (borradores, resumenes de parrafos, continuacion de documentacion) con 4.096 tokens de contexto.
- Traduccion chino-ingles en pipelines de contenido, aprovechando el brazo V33-DPO2 fusionado, con revision humana obligatoria por la escasa capacidad general del modelo.
- Pruebas de tool calling y agentes basicos en entornos de desarrollo: el brazo V32 habilita llamadas a herramientas dentro de flujos de un solo paso o encadenados sencillos, adequate para validar integraciones antes de pasar a modelos mayores.
- Aprendizaje y docencia sobre el ciclo completo de entrenamiento de un LLM: el repositorio fuente documenta pre-entrenamiento, limpieza de datos SFT, evaluacion por checkpoints y mezcla de pesos, lo que permite usarlo como estudio de caso en cursos de IA.
- Evaluacion de tecnicas de fusion de pesos (model soups): sirve como ejemplo practico de como combinar expertos especializados con un checkpoint general para recuperar amplitud sin perder comportamiento especifico.

## Benchmarks y rendimiento
No se han publicado resultados completos de benchmarks en la informacion disponible. La model card indica explicitamente que se centra en como se construyo el modelo y no en una tabla larga de puntuaciones bajas; menciona de forma cualitativa un tablero interno de 610 preguntas y senales parciales de GSM8K-1 (truncado en el texto proporcionado), pero sin valores numericos que puedan reportarse sin inventar.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 3,0 GB en BF16/FP16 (los pesos ocupan 3,0 GB en el repo); en cuantizacion de 8 bits, alrededor de 1,6-2,0 GB, y en 4 bits, alrededor de 1,0-1,2 GB, sin incluir cache KV.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM para BF16; con cuantizacion, es viable en GPUs consumer de 4-8 GB (por ejemplo RTX 3060, RTX 4060, RTX 4070 o RTX 4090 como opciones sobradas).
- Cabe en GPU consumer: si, en la mayoria de GPUs actuales con 8 GB o mas; tambien en portatiles con 6-8 GB en cuantizacion.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (obligatorio por la configuracion personalizada); vLLM y TGI son compatibles en principio con arquitecturas Qwen3, pero no hay confirmacion en la informacion proporcionada; llama.cpp/Ollama requeririan convertidores especificos no documentados.
- Latencia y throughput estimados: no se facilitan valores de inferencia; solo se conoce el ritmo de entrenamiento (~21,6 mil tokens/s en 2 x A800 80 GB).
- El cache KV para 4.096 tokens con 4 cabezas KV y `d_model=2304` es pequeno (decenas de MB a pocos cientos de MB segun lote), por lo que la VRAM dominante son los pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Laniakea-1.5B-SFT-Soup-from-scratch | 1,51 B | 4.096 | zh, en | MIT | Pre-entrenado desde cero, weight soup, research preview |
| Qwen2.5-1.5B-Instruct | ~1,54 B | 32.768 (segun la version) | multilingues | Apache 2.0 | Modelo maduro con RLHF y evaluacion publica; no verificable en la informacion proporcionada |
| Llama-3.2-1B-Instruct | ~1,24 B | 8.192 | en (multilingue limitado) | Llama Community License | Ecosistema amplio, no pre-entrenado por el autor |
| SmolLM2-1.7B-Instruct | ~1,7 B | 8.192 (variable) | en | Apache 2.0 | Entrenado por Hugging Face con datos abiertos |

Advertencia: los datos de los tres modelos de comparacion no aparecen en la informacion suministrada y deben verificarse en sus respectivas model cards antes de usarse en una decision tecnica. La ventaja diferencial de Laniakea es la trazabilidad completa del pre-entrenamiento desde cero y la licencia MIT permisiva; su desventaja es la ventana de 4.096 tokens, la ausencia de RLHF/red-teaming y la falta de benchmarks publicados.

## Limitaciones y advertencias
- Estado de "research preview": el propio autor lo describe como una linea base de investigacion, no como un modelo de frontera ni un producto de chat.
- Capacidad modesta: la model card reconoc[e] que el rendimiento general es limitado; no se debe usar como sustituto de modelos mas grandes en tareas criticas.
- Sin RLHF ni red-teaming de seguridad sobre la version fusionada: la mezcla se hizo a partir de brazos SFT/DPO, pero no paso por alineamiento de preferencias ni evaluacion de seguridad; el riesgo de respuestas dañinas o sesgadas es alto.
- Sesgos conocidos: no se documentan sesgos especificos; al entrenarse con datos en chino e ingles y con un SFT reducido, es previsible un sesgo hacia esos idiomas y culturas, y sobre-representacion de temas presentes en el dataset SFT.
- Riesgo de alucinacion: propio de modelos de 1,5 B con 45,8 B de tokens; el conocimiento factual sera limitado y las citas o datos numericos pueden ser inventados con facilidad.
- Cobertura limitada de idiomas: solo chino e ingles declarados; el rendimiento en espanol u otros idiomas no esta garantizado.
- Contexto corto (4.096 tokens): insuficiente para documentos largos o conversaciones multi-turno extensas; no hay extension de contexto documentada.
- Dependencia de codigo remoto: requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; auditar `LaniakeaConfig`/`LaniakeaForCausalLM` antes de desplegar en produccion.
- Compatibilidad de ecosistema limitada: al no ser un checkpoint Qwen pese a compartir layout, herramientas que buscan `qwen3` o `qwen2` no lo reconoceran; puede ser necesario parchear convertidores a GGUF o configuraciones de vLLM.
- Licencia MIT: permite uso comercial, modificacion y redistribucion sin condiciones, pero no incluye garantias; la responsabilidad por el uso recae en el implementador.
- Uso de hardware: entrenado con 45,8 B de tokens en 2 x A800, reproducible en teoria por terceros, pero con costes energetic[et]icos y de tiempo relevantes.

## Enlaces
- Hugging Face: https://huggingface.co/WILL-GSL/Laniakea-1.5B-SFT-Soup-from-scratch
- Modelo base SFT final: https://huggingface.co/WILL-GSL/Laniakea-1.5B-from-scratch
- Repositorio de entrenamiento: https://github.com/Apple-TWININGS/Training-1.514B-transformer-from-scratch
- Informe de la mezcla de pesos: SFT-Soup-report.md (en el repositorio de Hugging Face del modelo)

# zenlm/zen-finance

## Resumen

Zen Finance (`zenlm/zen-finance`) es un preset de dominio de 8B parametros publicado por Zen LM, proyecto co-desarrollado por Hanzo AI, Inc. (San Francisco) y Zoo Labs Foundation. Se presenta como un modelo de generacion de texto orientado a terminologia financiera y flujos de analisis documental, con licencia Apache-2.0 y distribuido en formato transformers/safetensors.

La caracteristica clave es que no se trata de un modelo entrenado de forma independiente: forma parte de un grupo de siete repositorios de "shared-weight domain preset" (`zen-pro`, `zen-finance`, `zen-legal`, `zen-medical`, `zen-multilingual`, `zen-sql`, `zen-translate`) que comparten exactamente los mismos pesos base de 8B. El diferenciador es la configuracion y el empaquetado para el dominio financiero, no un ajuste de pesos especifico por dominio.

Es relevante para desarrolladores que necesitan un modelo abierto de ~8.190 millones de parametros con licencia permisiva para tareas de analisis financiero en ingles, y tambien como aviso metodologico: conviene verificar si el preset aporta realmente comportamiento diferenciado frente al modelo base compartido antes de asumir capacidades de especializacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tag `qwen3`; detalles de capas no disponibles) |
| Parametros totales | 8.190.735.360 (~8,19B) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo solo con pesos safetensors; sin GGUF publicado) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La model card identifica el modelo con el tag `qwen3`, lo que apunta a una arquitectura transformer derivada de la familia Qwen 3, con 8.190.735.360 parametros totales segun los metadatos del Hub. No se especifican numero de capas, dimensiones ocultas, mecanismo de atencion ni longitud de contexto en la informacion disponible.

El repositorio se describe explicitamente como un "shared-weight domain preset": los siete repositorios del grupo comparten los mismos pesos base de 8B y no son siete modelos especialistas entrenados por separado. No se publican datos sobre corpus de entrenamiento, numero de tokens, composicion del dataset, ni sobre fases de RLHF, DPO o ajuste supervisado. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. El tamano del repo (16,4 GB) es coherente con pesos en precision bf16/fp16 de un modelo de ~8,2B.

## Capacidades

- Generacion de texto en ingles con marcado enfasis de dominio en terminologia financiera y analisis de documentos financieros, segun la documentacion del preset.
- Compatibilidad con el pipeline `text-generation` de transformers y con Text Generation Inference (`text-generation-inference`, `endpoints_compatible` en los tags).
- Integracion con el ecosistema Zen LM, que incluye presets hermanos para legal, medical, SQL, traduccion, multilingue y un preset general (`zen-pro`).
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: limitadas declarativamente a ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Analisis de informes financieros: extraccion y resumen de estados de resultados, balances y flujos de caja en ingles, aprovechando el enfasis del preset en terminologia financiera.
- Asistencia en documentacion regulatoria: redaccion y revision de memorandos y notas de cumplimiento financiero en ingles, con la ventaja de una licencia Apache-2.0 que permite uso comercial interno.
- Clasificacion y etiquetado de documentos de mercado: procesamiento por lotes de filings, notas de prensa y comunicados para categorizarlos por tematica, riesgo o evento corporativo.
- Preguntas y respuestas sobre corpus financieros: construccion de un asistente sobre una base documental propia (10-K, 10-Q, prospectos) siempre que se fije y valide la ventana de contexto, no documentada publicamente.
- Generacion de borradores de comentario de mercado: sintesis de movimientos, comparativas de sectores y resumenes ejecutivos para boletines internos.
- Prototipado de pipelines financieros en entornos de investigacion: al ser un modelo abierto de 8B y licencia permisiva, sirve como baseline reproducible frente a APIs propietarias.
- Despliegue en infraestructura propia con TGI: los tags `text-generation-inference` y `endpoints_compatible` indican compatibilidad con servidores TGI estandar para exponer un endpoint HTTP de generacion de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 16,4 GB solo de pesos, mas overhead de activaciones y cache KV; en la practica se recomienda >=24 GB para contexto moderado.
- Cuantizacion: no se publican versiones GGUF/AWQ/GPTQ en el repositorio; cualquier cuantizacion seria responsibility del usuario y no esta documentada como soportada oficialmente.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A6000 para produccion; una RTX 4090 (24 GB) es el limite practico para bf16 con contexto corto.
- Consumer GPU: cabe en RTX 4090 24 GB en bf16 con margen ajustado; en GPUs de 16 GB solo seria viable con cuantizacion no publicada por el autor.
- Opciones de despliegue: transformers (`AutoModelForCausalLM`) y Text Generation Inference (segun los tags `text-generation-inference` y `endpoints_compatible`). Compatibilidad con llama.cpp, Ollama o vLLM no esta documentada.
- Latencia y throughput: no disponibles (no publicados).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zenlm/zen-finance | ~8,19B | No disponible | Apache-2.0 | Hugging Face, transformers | Preset de dominio con pesos compartidos con 6 repos hermanos |
| Llama 3.1 8B Instruct | 8,03B | 128K (segun documentacion de Meta) | Llama 3.1 Community License | Hugging Face, ecosistema amplio | No verificado contra datos de esta ficha; referencia de categoria 8B |
| Qwen3 8B | ~8B | No disponible en esta ficha | Apache-2.0 | Hugging Face | Familia citada en los tags del modelo |
| zenlm/zen-pro | ~8,19B | No disponible | Apache-2.0 | Hugging Face | Pesos base compartidos con zen-finance; preset general |

Nota: los datos de los modelos alternativos provienen de conocimiento general de categoria y no han sido verificados contra la informacion proporcionada; las filas de zen-pro y zen-finance si estan documentadas en la model card de este repositorio.

## Limitaciones y advertencias

- Preset de pesos compartidos: los siete repositorios del grupo comparten los mismos pesos de 8B; no debe asumirse que `zen-finance` este entrenado especificamente para finanzas ni que supere al modelo base en tareas del dominio.
- Solo ingles: el campo `language` declara unicamente `en`; no hay soporte declarado para espanol u otros idiomas.
- Contexto no documentado: la longitud de ventana de contexto no se publica, lo que impide planificar tareas con documentos largos sin pruebas empiricas previas.
- Riesgo de alucinacion: no se documenta ninguna mitigacion (RLHF, DPO ni evaluaciones); en un dominio financiero esto es especialmente sensible y exige verificacion humana.
- Sesgos conocidos: no disponibles. No se publica informacion sobre composicion del dataset de entrenamiento.
- Ausencia de benchmarks: no hay resultados publicados de MMLU, HumanEval, GSM8K ni evaluaciones financieras especificas.
- Adopcion baja: 117 descargas y 0 likes en el momento de redactar esta ficha; el ecosistema y la documentacion externa son limitados.
- Licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; conviene revisar `LICENSE` y `NOTICE` en el repositorio por posibles condiciones adicionales de atribucion.
- Cuantizaciones no oficiales: no hay GGUF ni otros formatos cuantizados publicados por el autor; desplegar en hardware consumer exige cuantizar por cuenta propia y validar la calidad resultante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenlm/zen-finance
- Coleccion Zen Finance: https://huggingface.co/collections/zenlm/zen-finance-financial-text
- Sitio del proyecto Zen LM: https://zenlm.io
- Documentacion: https://docs.zenlm.io
- Blog: https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo

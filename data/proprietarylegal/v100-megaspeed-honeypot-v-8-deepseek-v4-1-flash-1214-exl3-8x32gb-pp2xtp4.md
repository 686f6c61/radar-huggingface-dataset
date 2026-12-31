# ProprietaryLegal/V100-MegaSpeed-Honeypot-V-8-DeepSeek-V4.1-Flash-1214-EXL3-8x32GB-PP2xTP4

## Resumen

V100-MegaSpeed-Honeypot-V-8 es una cuantización mixta del modelo MoE DeepSeek-V4.1-Flash-1214, desarrollada por Nick Mermiges (PLI Labs / ProprietaryLegal) y publicada en Hugging Face. Su objetivo es meter los 15.360 expertos enrutados del modelo en la memoria de ocho tarjetas Tesla V100-SXM2 de 32 GB (arquitectura Volta, SM70), algo imposible con el checkpoint original en MXFP4, que ocupa 279 GiB solo en expertos. Para ello combina expertos conservados en el formato 4-bit original de DeepSeek con otros cuantizados en EXL3 a una media de 2,4 bits por peso.

El paquete está diseñado específicamente para un motor propio (fork de vLLM con kernels para Volta, decodificación especulativa y paginado de expertos) distribuido en un repositorio de GitHub, con configuración fija de dos etapas de pipeline y cuatro tarjetas por etapa (PP2xTP4). El repositorio pesa 211,4 GB y las tablas de búsqueda Engram (110,6 GB) se leen desde disco NVMe durante la inferencia. El autor reporta 327 tokens/s escribiendo código en un chat y capacidad para cuatro conversaciones simultáneas de hasta 524.288 tokens.

Es relevante porque demuestra una vía práctica de servir un modelo MoE de frontera en hardware Volta descatalogado —ampliamente disponible en clústeres y segunda mano— en lugar de requerir H100 o Blackwell, con una fidelidad declarada del 95,2 % en coincidencia del siguiente token frente al modelo completo (que consigo mismo coincide en el 98,5 %).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (DeepSeek-V4.1-Flash-1214), con tablas de búsqueda Engram |
| Parametros totales | no disponible (15.360 expertos enrutados; peso del repo cuantizado: 211,4 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 524.288 tokens (cuatro chats simultáneos) |
| Tipos de cuantizacion | Mixta: MXFP4 original de DeepSeek (4,25 bits/peso) + EXL3 a 2,4 bits/peso de media |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors y GGUF (repo etiquetado con ambos), pero con layout propietario del motor del autor |

## Arquitectura y entrenamiento

El modelo base es el MoE DeepSeek-V4.1-Flash-1214, del que se han conservado sin redondear 7.449 de los 15.360 expertos enrutados en su formato MXFP4 nativo (4,25 bits por peso); el resto se ha cuantizado a EXL3 con distintos anchos, en promedio 2,4 bits por peso. El autor indica que buena parte de esos expertos EXL3 se codificaron sobre texto público, con abundante contenido legal (dataset `pile-of-law/pile-of-law`). El checkpoint está troceado para dos etapas de pipeline de cuatro tarjetas cada una (PP2xTP4) y presenta una capa Engram de tablas de búsqueda de 110,6 GB que se consulta desde disco durante el decodificado.

El motor de inferencia (en el repo de GitHub) soporta decodificación especulativa y ofrece generación greedy en las cifras reportadas. El autor también cita el dataset `brandonmusic/DeepSeek-V4.1-Flash-1214-OnPolicy-T1-Rollouts`, aunque no detalla si se empleó para calibrar la cuantización, para ajuste de los expertos EXL3 o para ambos. No se describe el esquema completo de entrenamiento del modelo base ni procesos RLHF/DPO en la información disponible.

## Capacidades

- Generación de texto en inglés, con los once idiomas adicionales del modelo base no verificados dentro de este paquete.
- Razonamiento y escritura de código, con velocidades medidas de 327 tokens/s en una conversación tras 1.024 tokens y 319 tokens/s en chats de 128.000 tokens.
- Contexto largo: maneja prompts nuevos de 128.000 tokens en 11,2 s (11.457 tokens/s de prefill) y follow-ups de 900 y 4.200 tokens dentro de contextos de 128.000 con latencia hasta primer token de 0,33 s y 0,73 s respectivamente.
- Múltiples conversaciones concurrentes: cuatro chats abiertos a la vez, de hasta 524.288 tokens cada uno.
- Decodificación especulativa integrada en el motor.
- Atención y emisión greedy en las cifras publicadas; decodificación con muestreo probabilística disponible pero sin métricas propias.
- No incluye visión: la torre visual del modelo base está excluida, es un modelo solo texto.
- Tool calling y capacidades de agente: no confirmadas en la información disponible.

## Casos de uso

- Servicio de asistente jurídico o análisis documental: los expertos EXL3 se calibraron sobre el dataset `pile-of-law/pile-of-law`, lo que los orienta hacia texto legal; el contexto de hasta 524.288 tokens permitiría cargar contratos o expedientes extensos completos. La licencia MIT del paquete no acredita la licencia del modelo base, que debe comprobarse antes de uso comercial.
- Atención al cliente con ventanas largas: cuatro chats simultáneos de 128.000 tokens a 319-327 tokens/s en generación permiten flujos multi-turno con mucho historial y refinamiento por seguimiento de bajo coste (hasta primer token de 0,33 s en follow-ups cortos).
- Generación de código en producción cuando no hay H100 disponibles: 327 tokens/s de código en un chat tras 1.024 tokens; suficiente para autocompletado y refactorización en pipelines en lote, aunque para CI/CD interactivo conviene comprobar tool calling, que aquí no está confirmado.
- Monitorización y análisis de logs y trazas: el prefill de 11.457 tokens/s permite ingerir prompts nuevos de 128.000 tokens en 11,2 s, útil para análisis de incidencias con contexto masivo.
- Despliegue en infraestructura Volta existente: clústeres con nodos de ocho V100-SXM2 32 GB con NVLink pueden servir un modelo de frontera sin renovar hardware; el repo incluye `scripts/install.sh` con verificación y smoke test.
- Evaluación y ajuste sobre expertos específicos: el autor mantiene versión de doce tarjetas con más expertos en MXFP4 original, útil para contrastar el efecto de sustituir expertos por EXL3 a 2,4 bits en términos de perplejidad y coincidencia de siguiente token.
- Investigación sobre cuantización selectiva de MoE: las distribuciones de anchos EXL3 por experto documentadas en las figuras del repo son un caso de estudio replicable sobre el equilibrio memoria-calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Las cifras de rendimiento siguientes son de sistema (sus propios V100-SXM2 32 GB, 2026-12-26, 230 W en las primeras cuatro tarjetas y 185 W en las otras cuatro, reloj de memoria 1.053 MHz), medidas sobre texto público y media de ejecuciones:

| Escenario | Resultado |
|---|---|
| Generación de código, un chat, tras 1.024 tokens | 327 tokens/s |
| Generación de código, chat de 128.000 tokens | 319 tokens/s |
| Prefill de prompt nuevo de 128.000 tokens | 11,2 s (11.457 tokens/s) |
| Primer token de follow-up de 900 tokens en chat de 128.000 | 0,33 s |
| Primer token de follow-up de 4.200 tokens en chat de 128.000 | 0,73 s |
| Tres chats de 128.000 tokens generando código a la vez | 598 tokens/s en suma |
| Chats simultáneos | 4, de hasta 524.288 tokens cada uno |
| Coincidencia del siguiente token con el modelo completo (media de seis tipos de texto) | 95,2 % (el modelo completo consigo mismo: 98,5 %) |

## Requisitos de hardware

- Ocho Tesla V100-SXM2 de 32 GB en dos placas NVLink de cuatro; el modelo no cabe en menos sin el esquema PP2xTP4.
- Ubicación de los pesos en NVMe rápido: la capa Engram de tablas de búsqueda (110,6 GB) se lee desde disco durante la inferencia y se recomienda una unidad NVMe.
- Sistema operativo: Ubuntu 24.04, con paquetes listados en `config/apt-packages.txt`.
- No cabe en GPU de consumo (ni en RTX 4090 ni similares): la configuración mínima son 8 × 32 GB de VRAM.
- Motor: exclusivamente el propio del autor en el repo de GitHub (vLLM afinado con kernels Volta); no cargan los pesos ni llama.cpp, Ollama, LM Studio, Transformers, ExLlamaV3 ni vLLM estándar.
- Rendimiento: 327 tokens/s de generación de código en un chat a tras 1.024 tokens, y 11,2 s para un prefill de 128.000 tokens en las condiciones descritas arriba.

## Comparativa con modelos similares

| Modelo | Parámetros / contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|
| Este paquete (ProprietaryLegal, V-8) | MoE 15.360 expertos enrutados; contexto hasta 524.288 tokens | MIT | 8 × V100-SXM2 32 GB con NVLink | 95,2 % de coincidencia con el modelo completo; motor propio |
| DeepSeek-V4.1-Flash-1214 (checkpoint original) | Modelo base, expertos en MXFP4 (279 GiB solo expertos) | consultar model card base | Requiere memoria muy superior a 256 GB | Referencia de calidad; incluye torre visual |
| DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw (Avifenesh) | EXL3 a 2,8 bits por peso | consultar | GPUs con soporte EXL3 estándar | Alternativa más general, no optimizada para V100 |
| V100-MegaSpeed-Honeypot-V-12 (mismo autor) | Doce tarjetas; más expertos en MXFP4 original | MIT | 12 × V100-SXM2 32 GB | Fuente de los 7.449 expertos originales que este paquete descarga |

## Limitaciones y advertencias

- El checkpoint no es portable: transforma, vLLM estándar, llama.cpp, Ollama, LM Studio y ExLlamaV3 no pueden cargarlo. El layout es específico de dos etapas de pipeline y cuatro tarjetas por etapa.
- Excluye la torre de visión del modelo base; es un modelo estrictamente de texto.
- Idioma documentado únicamente inglés; el multilingüismo del modelo base no está verificado en esta cuantización.
- El paquete cuantiza un número considerable de expertos a 2,4 bits de media, lo que puede degradar la calidad en dominios poco representados en el texto de calibración (sobre todo fuera de lo legal). No se ofrece evaluación por tarea (HumanEval, MMLU, GSM8K) en la información disponible.
- Los 7.449 expertos originales no están en el repo: los scripts los descargan del repo de la versión de doce tarjetas, con 140 GB adicionales.
- El uso comercial requiere revisar la licencia del modelo base DeepSeek-V4.1-Flash-1214; la licencia MIT aplica al paquete de cuantización, no automáticamente al modelo subyacente.
- Los benchmarks reportados son de sistema y fidelidad de siguiente token, no de capacidades; el autor no aporta arneses comparables con otros modelos.
- La fidelidad declarada (95,2 % de siguiente token) es una media sobre seis tipos de texto y no garantiza comportamiento equivalente en tareas de código o razonamiento largo.
- Las tablas Engram dependen de una lectura desde disco NVMe; una unidad más lenta o problemas de paginación pueden aumentar la latencia.

## Enlaces

- Hugging Face: https://huggingface.co/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-8-DeepSeek-V4.1-Flash-1214-EXL3-8x32GB-PP2xTP4
- Repositorio de GitHub del motor: https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-8-DeepSeek-V4.1-Flash-1214-EXL3-8x32GB-PP2xTP4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Paquete EXL3 alternativo (Avifenesh): https://huggingface.co/Avifenesh/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw
- Página del autor: https://proprietarylegal.ai/labs.html / https://proprietarylegal.ai
- Dataset Pile of Law: dataset:pile-of-law/pile-of-law
- Dataset de rollouts On-Policy T1: dataset:brandonmusic/DeepSeek-V4.1-Flash-1214-OnPolicy-T1-Rollouts

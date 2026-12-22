# reaperdoesntknow/TameLM

## Resumen

TameLM es un checkpoint de lenguaje experimental publicado por el usuario reaperdoesntknow en Hugging Face, identificado internamente como `tamelm_two_axis` dentro de la familia conceptual TAMELM. El modelo implementa una arquitectura propia que combina atención enrutada (routed attention), atención de profundidad (depth attention) y un mezclador de expertos (MoE) sin descarte de tokens (dropless), con un total de 1.431.506.840 parámetros y una longitud máxima de secuencia configurada de 8192 tokens. El repositorio incluye pesos en safetensors, tokenizador, `config.json` y código de modelo personalizado (`modeling_tamelm.py`).

Se trata de un artefacto de investigación, no de un modelo listo para producción: la propia model card advierte que no se ha documentado receta de entrenamiento, ni datos, ni evaluación reproducible, y que no existen resultados de benchmarks. Su relevancia actual es, por tanto, arquitectónica: explora una configuración poco habitual (atención con 32 cabezas de consulta y solo 2 de clave/valor, 16 expertos con top-k 2, y un mecanismo de profundidad con 4 slots) que puede interesar a investigadores en diseños alternativos de transformers y MoE.

El modelo tiene 2448 descargas registradas y 0 likes en el momento de la consulta, con licencia no declarada y sin idiomas especificados. Cualquier uso en aplicaciones reales exige evaluación independiente previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TAMELM (`tamelm_two_axis`): atención enrutada + depth attention + MoE dropless |
| Parametros totales | 1.431.506.840 (~1,43 mil millones) |
| Parametros activos | no disponible (MoE con 16 expertos y top-k 2; no se publica el recuento activo) |
| Longitud de contexto | 8192 tokens (máximo configurado) |
| Tipos de cuantizacion | no disponible (dtype configurado: float32; no se publican cuantizaciones) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (no se declara licencia en el repositorio) |
| Formato de pesos | safetensors (repo de 11,5 GB) |
| Capas | 12 |
| Dimensión de embedding | 768 |
| Cabezas de consulta | 32 |
| Cabezas clave/valor | 2 |
| Expertos | 16 (top-k 2, dimensión oculta 1536) |
| Modo de profundidad | attention (dimensión 256, 8 cabezas, 4 slots) |
| Backend de atención | flex (FlexAttention) |
| Backend de expertos | grouped (grouped-GEMM) |
| Vocabulario | 49152 |
| Versión de Transformers registrada | 5.5.0 |
| Uso de caché | false |
| Librería | transformers (código personalizado, `custom_code`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal con dos ejes de procesamiento: por un lado, atención enrutada con 32 cabezas de consulta y únicamente 2 cabezas de clave/valor (una ratio de compartición muy agresiva, orientada a reducir el coste de memoria de la caché KV); por otro, un eje de profundidad (depth attention) con dimensión 256, 8 cabezas y 4 slots, configurado en modo `attention`. El bloque de mezclador de expertos es un MoE dropless con 16 expertos, top-k 2 y dimensión oculta de 1536 por experto, ejecutado mediante backend `grouped` (grouped-GEMM). La implementación incluye alternativas densas de referencia y aceleración opcional con CUDA FlexAttention y Triton.

El export incluye además una implementación `FoldUnfoldReasoning` con configuración `reasoning_mode="fold_unfold"`, 3 pasos de razonamiento, 2 slots, 4 cabezas, lectura directa, plegado inicial, revisita completa y sesgo de posición relativa, junto con embeddings sinusoidales y 2 bancos de expertos con bank top-k 2. La model card insiste en que estos son ajustes arquitectónicos y no resultados de razonamiento medidos.

No hay información sobre entrenamiento: ni número de tokens, ni composición del dataset, ni si hubo RLHF, DPO o ajuste por instrucciones. Tampoco se especifican optimizador, hardware de entrenamiento, duración ni criterios de selección de checkpoint. El dtype configurado es float32, pero la model card aclara que eso no refleja la precisión de entrenamiento.

## Capacidades

- Generación de texto autoregresiva (pipeline `text-generation` en Hugging Face).
- Procesamiento de secuencias de hasta 8192 tokens, si bien no hay evidencia de calidad en contexto largo.
- Razonamiento multi-paso mediante el módulo `FoldUnfoldReasoning` configurado (3 pasos, 2 slots), sin resultados medidos que lo respalden.
- Mezcla de expertos con enrutamiento top-k 2 sobre 16 expertos y 2 bancos de expertos.
- Tokenizador propio con vocabulario de 49152 entradas.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes: no disponible (no documentado).
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Visión, audio u otras modalidades: no disponibles.
- Modo de pensamiento explícito: no disponible (solo la configuración fold/unfold descrita).

## Casos de uso

- Investigación sobre arquitecturas de atención eficiente: el modelo permite estudiar el efecto de comprimir las cabezas clave/valor a 2 frente a 32 cabezas de consulta, útil para líneas de trabajo sobre reducción de la caché KV en inferencia.
- Experimentación con MoE dropless: sirve como banco de pruebas para comparar enrutamiento top-k 2 con 16 expertos frente a MoE con descarte de tokens, midiendo balanceo de carga y utilización de expertos.
- Estudio de mecanismos de profundidad (depth attention): los 4 slots y la dimensión 256 permiten analizar si el cómputo recurrente en profundidad aporta ventajas frente a apilar más capas.
- Evaluación de `FoldUnfoldReasoning`: el módulo configurado con plegado, revisita y sesgo de posición relativa es un objeto de estudio para investigar razonamiento iterativo en modelos pequeños.
- Pruebas de integración de código personalizado en Transformers: el repositorio usa `auto_map` con `TAMEConfig` y `TAMELM`, por lo que es útil para validar flujos de carga con `trust_remote_code` y fijado de revisión.
- Benchmarking de backends de aceleración: la implementación ofrece rutas densas de referencia y rutas FlexAttention/Triton grouped-GEMM, lo que permite comparar latencia y throughput entre backends en la misma arquitectura.
- Prototipado académico de generación de texto a pequeña escala: con ~1,43 mil millones de parámetros y contexto de 8192 tokens, puede emplearse en experimentos de laboratorio con presupuesto de cómputo limitado, siempre que se evalúe la calidad antes de cualquier uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se afirman puntuaciones de benchmark, mejoras comparativas ni claims de preparación para producción.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa a partir del tamaño (1,43 mil millones de parámetros), en float32 los pesos ocuparían aproximadamente 5,7 GB; en float16/bfloat16, unos 2,9 GB; en cuantización de 8 bits, unos 1,4 GB; y en 4 bits, unos 0,7 GB. Estas cifras son estimaciones y no proceden de la documentación del modelo.
- GPU recomendadas: no disponible. El modelo declara aceleración opcional con CUDA FlexAttention y Triton grouped-GEMM, lo que sugiere GPUs NVIDIA compatibles con dichos backends.
- ¿Cabe en GPU de consumo? No confirmado. Por tamaño de pesos, cabría en GPUs de consumo con 8 GB o más en precisiones reducidas, pero la ausencia de receta de carga validada impide garantizarlo.
- Opciones de despliegue: la model card solo documenta carga mediante Transformers con código personalizado (`trust_remote_code`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato publicado es safetensors, no GGUF.
- Latencia y throughput estimados: no disponibles.
- Nota importante: la model card afirma que no se ha validado una receta de carga y generación de extremo a extremo, y que no se ofrece garantía de inferencia independiente del hardware.

## Comparativa con modelos similares

No se dispone de benchmarks del modelo, por lo que la comparación se limita a parámetros, contexto y licencia frente a alternativas de tamaño comparable. Los datos de los modelos comparados son los habitualmente publicados por sus autores y deben verificarse en sus fichas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TameLM | ~1,43 mil millones (MoE, 16 expertos, top-k 2) | 8192 | no disponible | Hugging Face, código personalizado |
| Llama 3.2 1B | ~1,24 mil millones | 128 000 | Llama 3.2 Community License | Hugging Face, ampliamente soportado |
| Qwen2.5 1.5B | ~1,54 mil millones | 32 768 | Apache 2.0 (según ficha del autor) | Hugging Face, ampliamente soportado |
| SmolLM2 1.7B | ~1,7 mil millones | 8192 | Apache 2.0 (según ficha del autor) | Hugging Face, ampliamente soportado |

TameLM se diferencia por su arquitectura MoE con depth attention y por el módulo fold/unfold, pero carece de licencia declarada, de benchmarks y de soporte en motores de inferencia estándar, lo que lo sitúa fuera de comparación práctica con los modelos anteriores para uso en producción.

## Limitaciones y advertencias

- Sin licencia declarada: el repositorio no asigna licencia al checkpoint. No se puede asumir uso comercial ni redistribución sin confirmar los términos con el propietario del repositorio.
- Sin evaluación: no hay benchmarks, ni informe de evaluación reproducible, ni datos de entrenamiento. No se puede afirmar calidad de generación, razonamiento ni multilingüismo.
- Riesgo de alucinación: no cuantificado. La model card advierte que la salida puede ser incorrecta, sesgada o insegura y que no debe usarse sin verificación independiente en decisiones consecuentes.
- Sesgos: no documentados. No hay información sobre composición del dataset ni análisis de sesgo.
- Idiomas: no especificados. No hay garantía de cobertura multilingüe más allá de lo que el tokenizador de 49152 entradas pueda soportar.
- Contexto largo: el límite configurado de 8192 tokens no implica calidad probada en esa ventana; la propia model card lo señala.
- Código personalizado: requiere `trust_remote_code` y revisión previa de `modeling_tamelm.py`. Se recomienda fijar una revisión del repositorio para reproducibilidad.
- Dependencias: la versión de Transformers registrada (5.5.0) es metadato de exportación, no un lockfile probado.
- Caché desactivada en configuración (`use_cache: false`), lo que puede afectar al rendimiento en generación autoregresiva.
- Compatibilidad de backends: FlexAttention y Triton grouped-GEMM dependen del runtime, hardware y paquetes instalados; las rutas densas de referencia son la alternativa.
- Repo de 11,5 GB para 1,43 mil millones de parámetros: el tamaño sugiere pesos en float32 y posibles artefactos adicionales; conviene revisar el contenido antes de descargar.
- Sin receta de carga validada: la model card indica que no se ha validado una receta de carga y generación de extremo a extremo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/reaperdoesntknow/TameLM
- Archivos del repositorio: https://huggingface.co/reaperdoesntknow/TameLM/tree/main
- Configuración publicada: https://huggingface.co/reaperdoesntknow/TameLM/blob/main/config.json
- Implementación del modelo: https://huggingface.co/reaperdoesntknow/TameLM/blob/main/modeling_tamelm.py
- Avisos de terceros: https://huggingface.co/reaperdoesntknow/TameLM/blob/main/THIRD_PARTY_NOTICES.txt

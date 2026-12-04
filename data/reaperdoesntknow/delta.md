# reaperdoesntknow/delta

## Resumen

delta es un checkpoint de lenguaje de investigación publicado por el usuario reaperdoesntknow en Hugging Face, construido sobre una arquitectura propietaria denominada TAMELM (variante `tamelm_two_axis`). El modelo combina atención enrutada, atención de profundidad y un mezcla de expertos (MoE) sin descarte de tokens (dropless), con 28 capas, dimensión de embedding de 512 y 4 expertos con top-k igual a 2. Cuenta con 410.256.184 parámetros totales según los pesos en safetensors, y una longitud máxima de secuencia configurada de 1024 tokens.

Se trata de un concepto de investigación, no de un modelo listo para producción. La propia model card advierte explícitamente de que los nombres de arquitectura y los campos de configuración describen la implementación, no una capacidad de razonamiento demostrada ni un rendimiento medido en benchmarks. No se documenta receta de entrenamiento, composición del dataset, número de tokens, ni resultados de evaluación reproducibles.

Su relevancia actual es acotada y de carácter exploratorio: sirve como artefacto para estudiar configuraciones arquitectónicas alternativas (atención FlexAttention, GEMM agrupado en Triton, atención de profundidad con slots) y como banco de pruebas para quienes investigan MoE de pequeño tamaño. No obstante, la ausencia de licencia declarada, de idiomas soportados y de informe de evaluación limita seriamente su uso fuera del ámbito de la experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TAMELM (`tamelm_two_axis`), transformer con atencion enrutada, atencion de profundidad y MoE dropless |
| Parametros totales | 410.256.184 |
| Parametros activos | no disponible (MoE con 4 expertos y top-k 2; no se publica el recuento activo medido) |
| Longitud de contexto | 1024 tokens (maximo configurado) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (no se declara licencia en el repositorio) |
| Formato de pesos | safetensors, con `config.json` y codigo custom `modeling_tamelm.py` |

Otros datos de configuracion publicados: 28 capas, dimension de embedding 512, 16 cabezas de query, 2 cabezas key/value, dimension de experto 2048, modo de profundidad `attention` con dimension 512, 4 cabezas de profundidad y 16 slots, backend de atencion `flex`, backend de experto `grouped`, vocabulario de 49152, dtype configurado float32, version de Transformers registrada 5.5.0, `use_cache: false`. Tamano del repositorio: 4.9 GB.

## Arquitectura y entrenamiento

delta implementa una arquitectura custom de tipo TAMELM con dos ejes de procesamiento: por un lado, un transformer con atencion enrutada (routed attention) y atencion de profundidad (depth attention), esta ultima con 4 cabezas y 16 slots sobre una dimension de 512; por otro, una capa de mezcla de expertos dropless con 4 expertos, top-k 2 y dimension oculta de 2048 por experto. El modelo usa atencion con multiples cabezas asimetrica (16 cabezas de query frente a 2 de key/value, lo que sugiere una variante de atencion con comparticion de claves y valores tipo GQA) y un vocabulario de 49152 tokens. La implementacion incluye alternativas densas de referencia y aceleracion opcional mediante CUDA FlexAttention y GEMM agrupado en Triton, con compatibilidad dependiente del runtime, el hardware y los paquetes instalados.

No se dispone de informacion sobre el entrenamiento: la model card indica explicitamente que el repositorio inspeccionado no documenta una receta completa ni un informe de evaluacion reproducible. Se desconocen los datasets y sus licencias, el preprocesamiento, la duracion o el numero de tokens de entrenamiento, los hiperparametros del optimizador, el hardware empleado y los criterios de seleccion de checkpoint. Tampoco se documenta si hubo RLHF, DPO u otra fase de alineamiento. La unica innovacion tecnica descrita es la propia configuracion arquitectonica (atencion enrutada, atencion de profundidad y MoE dropless), sin resultados que respalden su eficacia.

## Capacidades

- Generacion de texto autoregresiva como tarea declarada en el pipeline (`text-generation`).
- Soporte de mezcla de expertos con enrutamiento top-2 sobre 4 expertos, lo que en teoria permite especializacion por token, aunque no se documenta ningun comportamiento observado.
- Atencion de profundidad con 16 slots, un mecanismo experimental cuyo efecto practico no esta evaluado ni descrito en la model card.
- Ejecucion mediante codigo custom (`trust_remote_code`), con `AutoConfig` y `AutoModelForCausalLM` mapeados a `modeling_tamelm.TAMEConfig` y `modeling_tamelm.TAMELM`.
- Aceleracion opcional con FlexAttention y GEMM agrupado en Triton, sujeta a compatibilidad de hardware y runtime.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio, modo thinking ni capacidades multilingues. Cualquier uso en esas direcciones requeriria validacion propia.

## Casos de uso

- Investigacion de arquitecturas MoE de pequeno tamano: el modelo permite experimentar con enrutamiento top-2 sobre 4 expertos y medir el efecto del balanceo de carga y del descarte de tokens en un entorno controlado, dado su reducido numero de parametros (410 M) y su implementacion abierta.
- Estudio de mecanismos de atencion alternativa: los 16 slots de atencion de profundidad y la atencion enrutada pueden analizarse con sondas de interpretabilidad para comparar patrones de atencion frente a un transformer denso de tamano similar.
- Pruebas de integracion de codigo custom en Transformers: sirve para validar flujos de carga con `trust_remote_code`, fijado de revisiones y empaquetado de implementaciones no nativas antes de llevarlas a otros modelos.
- Benchmarking de backends de aceleracion: al incluir rutas densas de referencia y rutas FlexAttention/Triton, permite comparar latencia y correccion numerica entre ambos caminos en GPU, siempre que se disponga de la pila CUDA adecuada.
- Docencia y demostraciones de arquitecturas hibridas: util para explicar en un curso o taller como se compone un MoE dropless con atencion asimetrica, sin necesidad de recursos de computo elevados.
- Prototipado de pipelines de generacion corta: con 1024 tokens de contexto, puede emplearse en tareas de continuacion de texto muy acotadas (por ejemplo, completar plantillas o generar titulares) en entornos de laboratorio, asumiendo verificacion manual de cada salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explicitamente que no se afirman puntuaciones de benchmark, mejoras comparativas ni garantias de preparacion para produccion.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en float32 suman aproximadamente 1,64 GB (410 M de parametros x 4 bytes); el repositorio ocupa 4,9 GB, lo que sugiere artefactos adicionales (tokenizer, copias u otros ficheros). En fp16 el peso seria de unos 0,82 GB, y en int8 unos 0,41 GB, aunque no se publican variantes cuantizadas oficiales.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM deberia poder alojar los pesos en float32, si bien la ruta FlexAttention/Triton requiere GPUs NVIDIA compatibles con CUDA y versiones de PyTorch/Triton adecuadas. No se especifican modelos concretos (A100, H100, RTX 4090) en la documentacion.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas con 6 GB o mas de VRAM, dado el reducido tamano del modelo, aunque no hay validacion publicada de carga y generacion extremo a extremo.
- Opciones de despliegue: al ser codigo custom, no es compatible de forma nativa con vLLM, TGI o llama.cpp sin adaptacion; la via documentada es Transformers con `trust_remote_code` y la implementacion `modeling_tamelm.py`. Ollama y llama.cpp requeririan conversion a GGUF, no disponible.
- Latencia y throughput: no disponibles. La model card indica que no se ofrece ninguna garantia de inferencia independiente del hardware y que la receta de carga y generacion no ha sido validada para esta card.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de delta que permitan una comparacion cuantitativa fiable. A modo orientativo estructural, se compara con alternativas de tamano y proposito similares, sin afirmar superioridad en ninguna metrica:

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| delta (reaperdoesntknow) | 410 M | 1024 | TAMELM custom con MoE y atencion de profundidad | no disponible | Hugging Face, codigo custom |
| Qwen2.5-0.5B | 494 M | 32 768 | Transformer denso con GQA | Apache 2.0 | Hugging Face, ampliamente soportado |
| SmolLM2-360M | 362 M | 8192 | Transformer denso | Apache 2.0 | Hugging Face, soporte en llama.cpp y Transformers |
| TinyLlama-1.1B | 1,1 B | 2048 | Transformer denso (Llama) | Apache 2.0 | Hugging Face, ecosistema amplio |

La comparacion relevante no es de rendimiento (no hay datos), sino de madurez: los modelos alternativos cuentan con licencia clara, evaluaciones publicadas y soporte en herramientas de despliegue estandar, mientras que delta es un artefacto de investigacion sin evaluacion ni licencia declarada.

## Limitaciones y advertencias

- Ausencia total de licencia: no se declara licencia en el repositorio, por lo que no se autoriza explicitamente su redistribucion ni su uso comercial. Es imprescindible contactar con el propietario antes de cualquier despliegue.
- Sin evaluacion publicada: no hay benchmarks, ni informe de sesgos, ni pruebas de memorizacion o seguridad. Cualquier afirmacion sobre su calidad carece de respaldo.
- Riesgo de alucinacion y salidas incorrectas: como todo modelo de lenguaje, puede generar contenido falso, sesgado o inseguro; la model card recomienda verificacion independiente antes de usar sus salidas en decisiones relevantes.
- Contexto muy limitado: 1024 tokens maximos configurados, insuficiente para conversaciones multiturno largas, analisis de documentos extensos o generacion de codigo con contexto amplio. Ademas, un limite configurado no equivale a calidad probada en contexto largo.
- Idiomas desconocidos: no se especifica que lenguas ha visto el modelo durante el entrenamiento; el soporte del castellano es una incognita.
- Codigo custom no auditado: requiere ejecucion con `trust_remote_code=True`, lo que implica ejecutar codigo de terceros. Conviene revisar `modeling_tamelm.py` y fijar una revision concreta del repositorio.
- Dependencias fragiles: la version de Transformers registrada (5.5.0) es metadato de exportacion, no un lockfile probado; la compatibilidad con la version instalada puede fallar. La ruta FlexAttention/Triton depende del hardware y de las versiones de CUDA, PyTorch y Triton.
- Sin receta de entrenamiento: se desconocen los datos, su procedencia y sus licencias, lo que impide evaluar riesgos de contaminacion o de propiedad intelectual.
- `use_cache: false` en la configuracion: la generacion autoregresiva puede ser mas lenta al no reutilizar la cache de claves y valores, aunque no se aportan mediciones.
- No apto para produccion: la propia card niega garantias de preparacion para produccion y de inferencia independiente del hardware.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/reaperdoesntknow/delta
- Ficheros del repositorio: https://huggingface.co/reaperdoesntknow/delta/tree/main
- Configuracion publicada: https://huggingface.co/reaperdoesntknow/delta/blob/main/config.json
- Implementacion custom del modelo: https://huggingface.co/reaperdoesntknow/delta/blob/main/modeling_tamelm.py

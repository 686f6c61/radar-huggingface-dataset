# reaperdoesntknow/delta

## Resumen

delta es un checkpoint experimental de la familia TAMELM publicado por el usuario reaperdoesntknow en Hugging Face. Se trata de un modelo de lenguaje de tipo causal con una arquitectura propia y no estandarizada, identificada en la configuracion como `tamelm_two_axis`, que combina atencion enrutada (routed attention), atencion de profundidad (depth attention) y una mezcla de expertos (MoE) sin descarte de tokens (dropless). El repositorio incluye pesos, configuracion, tokenizer y el codigo de implementacion en `modeling_tamelm.py`, lo que lo convierte en un artefacto de investigacion mas que en un modelo listo para produccion.

El modelo cuenta con 410.256.184 parametros totales segun los safetensors publicados, 28 capas, dimension de embedding de 512 y una ventana de contexto maxima configurada de 1024 tokens. La configuracion declara 4 expertos con top-k 2 y una dimension oculta de experto de 2048, ademas de 16 cabezas de consulta y 2 cabezas clave/valor (atencion con KV sharing). El vocabulario es de 49152 tokens y el dtype configurado es float32.

Su relevancia actual es limitada y de caracter exploratorio: el propio autor advierte que la model card documenta los artefactos publicados y no demuestra capacidad de razonamiento ni rendimiento en benchmarks. No se declara licencia, no se especifican idiomas ni datos de entrenamiento, y no se ha validado una receta de carga y generacion extremo a extremo. Es util para quien quiera estudiar la implementacion de TAMELM, no como base para aplicaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TAMELM (`tamelm_two_axis`), transformer con atencion enrutada, atencion de profundidad y MoE dropless |
| Parametros totales | 410.256.184 |
| Parametros activos | no disponible (MoE con 4 expertos, top-k 2; el numero de parametros activos no esta publicado) |
| Longitud de contexto | 1024 tokens (maximo configurado) |
| Tipos de cuantizacion | no disponible (solo se declara dtype float32 en configuracion) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (no se declara licencia en el repositorio) |
| Formato de pesos | safetensors (con codigo custom en `modeling_tamelm.py`) |

Otros datos de configuracion: 28 capas, dimension de embedding 512, 16 cabezas de consulta, 2 cabezas clave/valor, 4 expertos con top-k 2, dimension oculta de experto 2048, modo de profundidad `attention`, dimension de profundidad 512, 4 cabezas de profundidad, 16 slots de profundidad, backend de atencion `flex`, backend de expertos `grouped`, vocabulario 49152, dtype configurado float32, version de Transformers registrada 5.5.0, uso de cache desactivado.

## Arquitectura y entrenamiento

La arquitectura es un transformer causal con variantes propias respecto al transformer estandar. Incorpora atencion enrutada y atencion de profundidad en un esquema de dos ejes (`two_axis`), ademas de una mezcla de expertos dropless con 4 expertos y enrutamiento top-2, lo que implica que cada token activa dos expertos sin descartar tokens durante el entrenamiento. La atencion usa 16 cabezas de consulta y solo 2 cabezas clave/valor, una forma de KV sharing que reduce el coste de memoria de la cache. El backend de atencion declarado es `flex` (FlexAttention) y el de expertos `grouped` (grouped GEMM), con alternativas densas/de referencia y aceleracion opcional via CUDA FlexAttention y Triton.

No hay informacion sobre el entrenamiento: la model card indica explicitamente que no se documenta una receta completa, ni datasets y sus licencias, ni preprocesado, ni duracion o numero de tokens, ni optimizador, hardware o criterios de seleccion de checkpoint. Tampoco se declara si hubo RLHF, DPO u otra fase de alineamiento. La unica innovacion tecnica documentada es la combinacion de atencion enrutada, atencion de profundidad y MoE dropless, junto con el uso de FlexAttention y grouped GEMM como backends de aceleracion.

## Capacidades

- Generacion de texto causal: es la unica capacidad declarada por el pipeline (`text-generation`).
- Mezcla de expertos con enrutamiento top-2 sobre 4 expertos, lo que en teoria permite especializacion por token, aunque no se documenta su comportamiento real.
- Atencion con KV sharing (16 cabezas de consulta, 2 clave/valor), orientada a reducir memoria de cache.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Contexto largo: limitado a 1024 tokens configurados; no hay evidencia de calidad en contexto largo.

## Casos de uso

- Investigacion de arquitecturas alternativas: el repositorio permite estudiar la implementacion de atencion enrutada, atencion de profundidad y MoE dropless en un modelo pequeno (410 M de parametros), replicando o modificando `modeling_tamelm.py` en un entorno controlado.
- Experimentos academicos con MoE de pocos expertos: util para comparar el comportamiento de un enrutamiento top-2 sobre 4 expertos frente a modelos densos de tamano similar en tareas acotadas de generacion.
- Pruebas de FlexAttention y grouped GEMM: sirve como banco de pruebas para medir el rendimiento de los backends `flex` y `grouped` en GPUs compatibles con CUDA y Triton.
- Prototipado de pipelines de carga con codigo custom: permite validar el flujo de `auto_map` (AutoConfig y AutoModelForCausalLM) y la ejecucion con remote code antes de integrar arquitecturas no estandar.
- Generacion de texto de corta longitud en entornos de laboratorio: con contexto de 1024 tokens, puede usarse para completar fragmentos o generar respuestas breves en experimentos internos, siempre con verificacion humana.
- Estudio de KV sharing y eficiencia de cache: el modelo permite analizar el ahorro de memoria derivado de usar 2 cabezas clave/valor frente a 16 de consulta en un modelo de 28 capas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se afirman puntuaciones de benchmark, mejoras comparativas ni garantias de preparacion para produccion.

## Requisitos de hardware

- VRAM estimada para inferencia: con 410 M de parametros en float32, los pesos ocupan aproximadamente 1,6 GB; en float16 o bfloat16, unos 0,8 GB. La memoria adicional depende de la cache de atencion y de la implementacion MoE.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para inferencia en precision reducida; para float32 se recomienda al menos 8 GB. No se especifican modelos concretos en la informacion disponible.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas de gama media con 6-8 GB o mas, aunque no hay validacion publicada.
- Opciones de despliegue: transformers con remote code (necesario por el codigo custom); no hay soporte confirmado para vLLM, llama.cpp, Ollama o TGI, ya que la arquitectura no es estandar.
- Latencia y throughput estimados: no disponible. La configuracion declara `use_cache: false`, lo que puede aumentar el coste de generacion autoregresiva.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan una comparacion rigurosa. Por tamano (410 M de parametros) podria situarse frente a modelos densos pequenos, pero no se dispone de resultados de benchmarks de delta para establecer la comparacion.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial ni redistribucion sin confirmar los terminos con el propietario del repositorio.
- Sin datos de entrenamiento: se desconocen datasets, su licencia, el numero de tokens y el proceso de alineamiento, lo que impide evaluar sesgos y memorizacion.
- Riesgo de alucinacion: la model card advierte que la salida puede ser incorrecta, sesgada o insegura y que no debe usarse sin verificacion independiente en decisiones relevantes.
- Contexto muy limitado: 1024 tokens maximos configurados, insuficiente para conversaciones multi-turno largas o documentos extensos.
- Idiomas no declarados: no hay garantia de calidad en castellano ni en ningun otro idioma.
- Codigo custom: requiere ejecucion con remote code y revision previa de `modeling_tamelm.py`; se recomienda fijar una revision del repositorio para reproducibilidad.
- Dependencias no validadas: la version de Transformers registrada (5.5.0) es metadato de exportacion, no un lockfile probado; la compatibilidad de backends depende del runtime, hardware y paquetes instalados.
- Sin receta de carga y generacion validada: no hay garantia de inferencia independiente del hardware.
- Sin benchmarks: no se puede afirmar capacidad de razonamiento ni calidad de generacion.
- `use_cache: false` en la configuracion: puede implicar mayor latencia en generacion larga.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/reaperdoesntknow/delta
- Archivos del repositorio: https://huggingface.co/reaperdoesntknow/delta/tree/main
- Configuracion publicada: https://huggingface.co/reaperdoesntknow/delta/blob/main/config.json
- Implementacion custom del modelo: https://huggingface.co/reaperdoesntknow/delta/blob/main/modeling_tamelm.py

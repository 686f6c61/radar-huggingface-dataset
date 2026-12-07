# Xa-AI/xaai-NEO-matrix-PRO

## Resumen

xaai-NEO-matrix-PRO es un modelo de lenguaje de tipo causal publicado por Xa-AI bajo licencia Apache 2.0. Se construye sobre la arquitectura LFM3 (`Lfm3ForCausalLM`), un diseño hibrido de 24 capas que intercala convoluciones causales de corto alcance, atencion de ventana deslizante y capas de atencion completa, con el objetivo de mantener calidad en contextos muy largos sin disparar el coste de memoria. El modelo se distribuye cuantizado en 8 bits (afin, `group_size: 64`) en formato MLX y safetensors, con un total de 1.728.801.536 parametros y un peso de repositorio de aproximadamente 1,9 GB.

La propuesta de valor es clara: ofrecer una ventana de contexto declarada de 262.144 tokens (256K) en un paquete que cabe en GPU de consumo y en Apple Silicon, algo poco habitual en modelos de ese orden de magnitud. El modelo esta orientado a razonamiento de alta senal, generacion de codigo, analisis tecnico y ejecucion sobre contexto ultra largo, y se etiqueta como "all use cases" en la model card.

Es relevante ahora porque combina tres tendencias del ecosistema abierto: arquitecturas hibridas (convolucion + atencion) que reducen el coste cuadratico de la atencion, cuantizacion agresiva con preservacion de calidad, y despliegue local en hardware asequible. La contrapartida es que se trata de un modelo muy reciente (publicado en diciembre de 2026), con cero descargas registradas y sin benchmarks publicados en la informacion disponible, por lo que su rendimiento real esta por validar de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm3ForCausalLM, hibrida de 24 capas (convolucion causal + atencion de ventana deslizante + atencion completa) |
| Parametros totales | 1.728.801.536 (~1,73 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | 8-bit affine, `group_size: 64` (pesos distribuidos ya cuantizados) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, libreria `mlx`), requiere `trust_remote_code=True` |
| Tamano del repositorio | ~1,9 GB |
| Dimension oculta / FFN | 2048 / 7680 |
| Cabezas de atencion | 16 Q / 4 KV (GQA, `head_dim: 128`) |
| Vocabulario | 128.000 tokens, embeddings atados |
| RoPE | parcial (`partial_rotary_factor: 0.5`), `rope_theta: 1.000.000` (completa) / 10.000 (deslizante) |
| Ventana deslizante | 256 tokens |
| Cache de convolucion | `conv_L_cache: 7` |

## Arquitectura y entrenamiento

El modelo emplea una topologia hibrida de 24 capas que combina tres mecanismos de procesamiento de secuencia: convoluciones causales de corto alcance (con cache de convolucion de 7), atencion de ventana deslizante local de 256 tokens y capas de atencion completa global. Esta mezcla permite que la mayor parte del coste de atencion se limite a ventanas locales, reservando la atencion completa para un numero reducido de capas, lo que hace viable el contexto de 256K con una huella de cache KV contenida. La atencion usa GQA con 16 cabezas de consulta y 4 de clave/valor (`head_dim` de 128), y el RoPE es parcial (factor 0,5) con `rope_theta` de 1.000.000 en las capas completas y 10.000 en las deslizantes.

La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esa informacion no esta disponible. Lo que si se explicita es el esquema de cuantizacion: pesos en 8 bits con cuantizacion afin y `group_size` de 64, empaquetados en un unico `model.safetensors` de aproximadamente 1,75 GB. El modelo usa normalizacion tipo sandwich y embeddings atados. No se documentan innovaciones adicionales como decodificacion especulativa ni atencion lineal mas alla del esquema hibrido descrito.

## Capacidades

- Generacion de texto causal conversacional y de formato largo.
- Razonamiento tecnico y analisis, con ajustes de muestreo recomendados por el autor para tareas de razonamiento (temperatura 0,3-0,5).
- Generacion de codigo con ajustes de baja temperatura (0,1) orientados a precision sintactica.
- Contexto ultra largo de hasta 262.144 tokens, pensado para sesiones de multiples horas o documentos extensos.
- Etiquetas think: la model card menciona razonamiento, aunque no detalla un modo de pensamiento explicito con etiquetas dedicadas.
- Soporte de plantilla de chat mediante `apply_chat_template` para conversaciones multi-turno.
- Capacidades multilingues limitadas: el unico idioma declarado es el ingles.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Analisis de repositorios y codebases extensos: con 256K tokens de contexto, el modelo puede ingerir varios ficheros o un arbol de proyecto completo y responder preguntas transversales sin trocear el codigo en fragmentos que pierdan coherencia entre modulos.
- Asistencia a programacion en local: su huella de ~1,7 GB y su cuantizacion de 8 bits permiten ejecutarlo en un portatil con Apple Silicon o en una GPU de consumo, lo que lo hace adecuado para autocompletado, generacion de funciones y revision de codigo sin depender de la nube.
- Revision de documentacion tecnica larga: manuales, especificaciones o contratos de cientos de paginas caben en la ventana de contexto, permitiendo extraccion de clausulas, resumenes estructurados y deteccion de inconsistencias en una sola pasada.
- Generacion de codigo en pipelines de CI/CD: con temperatura baja (0,1) y penalizacion de repeticion de 1,1, puede integrarse en tareas de generacion de tests, parches o migraciones sobre fragmentos de codigo, siempre con revision humana dado que no se documenta tool calling.
- Analisis forense de logs y trazas: sesiones de depuracion con decenas de miles de lineas de log pueden procesarse en contexto completo, correlacionando eventos distribuidos a lo largo de la traza.
- Prototipado rapido de asistentes conversacionales en ingles: la plantilla de chat y el formato MLX permiten desplegar un asistente multi-turno en LM Studio o en un entorno MLX sin infraestructura dedicada.
- Educacion y tutoria tecnica: explicacion paso a paso de algoritmos, estructuras de datos y conceptos de ingenieria, con contexto suficiente para mantener el hilo de una sesion larga de estudio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7-2 GB para los pesos en 8 bits, mas la cache KV. Con GQA (4 cabezas KV) y ventana deslizante, el coste de cache crece de forma mas contenida que en un transformer denso equivalente, pero a 256K tokens la cache KV sigue siendo el factor dominante y puede requerir varios GB adicionales.
- GPU recomendadas: cualquier GPU con 4-8 GB de VRAM para contextos moderados; para explotar 256K tokens conviene una GPU con 16-24 GB o mas (RTX 4090, A100, H100) o Apple Silicon con memoria unificada amplia.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060/4060 (8-12 GB) para contextos cortos y medios, y en Mac con chip M-series gracias al backend MLX.
- Opciones de despliegue: MLX (libreria nativa del repo), Transformers con `trust_remote_code=True`, LM Studio. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible; la cuantizacion es especifica de MLX (8-bit affine), lo que limita la portabilidad a otros runtimes sin reconversion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones oficiales en la informacion proporcionada. A continuacion se comparan caracteristicas estructurales con alternativas de tamano y proposito similares, marcando como "no disponible" los campos sin datos verificables.

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| xaai-NEO-matrix-PRO | ~1,73 mil millones | 256K | Apache 2.0 | safetensors MLX 8-bit | Hibrido conv + sliding + full attention |
| Alternativa compacta de ~1-2B (generica) | ~1-2 mil millones | 8K-32K tipico | variable | safetensors, GGUF | Contexto mucho menor; rendimiento no comparable sin datos |
| Alternativa de ~7B (generica) | ~7 mil millones | 32K-128K tipico | variable | safetensors, GGUF | Mayor calidad potencial pero 4x mas pesado; no cabe igual en consumo |

No se identifican en la informacion disponible modelos concretos directamente comparables con datos de rendimiento publicados; la comparativa cuantitativa queda pendiente de evaluacion independiente.

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- No hay benchmarks publicados ni evaluaciones independientes; las afirmaciones de la model card sobre calidad en razonamiento y codigo no estan verificadas.
- Riesgo de alucinacion inherente a modelos de este tamano (~1,7B), especialmente en tareas de conocimiento factual y razonamiento complejo.
- La cuantizacion de 8 bits ya aplicada en los pesos limita la precision frente a un modelo en bfloat16; no se documenta la perdida de calidad asociada.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor; conviene auditar el codigo antes de usarlo en produccion.
- La cuantizacion affine especifica de MLX dificulta el uso en runtimes no-MLX (vLLM, llama.cpp, Ollama) sin reconversion, lo que reduce las opciones de despliegue en servidor.
- Cero descargas registradas en el momento de la consulta y publicacion muy reciente: ecosistema, soporte comunitario y validacion practica son practicamente inexistentes.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados que requieran interaccion con herramientas.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; la responsabilidad de validacion recae en el integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xa-AI/xaai-NEO-matrix-PRO
- Perfil del autor: https://huggingface.co/Xa-AI
- Todos los modelos del autor: https://huggingface.co/Xa-AI
- Modelos en tendencia del autor: https://huggingface.co/models?sort=trending&search=Xa-AI
- Discusiones de la comunidad: https://huggingface.co/Xa-AI/xaai-NEO-matrix-PRO/discussions

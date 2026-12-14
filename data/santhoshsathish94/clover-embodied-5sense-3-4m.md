# Santhoshsathish94/Clover-Embodied-5Sense-3.4M

## Resumen

Clover-Embodied-5Sense-3.4M es un modelo de investigación de 3.410.475 parámetros (6,51 MB en BF16) desarrollado por Santhoshsathish94 como parte de la familia "Clover Unobstructed Learning". No es un modelo de lenguaje: se presenta como un sistema de percepción encarnada multimodal que procesa visión 3D, audio no lingüístico a 16 kHz y señales mecánicas de 32 rotores a 1 kHz, con el objetivo declarado de descubrir leyes físicas y relaciones espaciales sin supervisión textual.

El autor reivindica capacidades muy específicas: reconocimiento de objetos COIL-20 con 100 % de pureza de vista y 100 % en vistas laterales/traseras no vistas (30/30), cinco relaciones espaciales (20/20) a partir de formas de onda WAV en tamil sin cadenas de texto, y el descubrimiento de una ley de palanca descentrada con R² = 0,999999 que permitió compilar una biblioteca compartida (`libclover_discovered_lever.so`) y lograr 20/20 lanzamientos fuera de alcance frente a 0/20 de las líneas base.

Su relevancia es limitada y de nicho: el repositorio no registra descargas ni "likes", el tamaño del repo es de 0,0 GB (los pesos no parecen estar publicados de forma verificable) y la librería declarada es `numpy`, sin pipeline de Hugging Face asociado. Debe tratarse como una propuesta de investigación no validada de forma independiente, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no es un transformer; sistema de percepción encarnada con módulos de visión, audio y "spine" mecánico, según la model card) |
| Parametros totales | 3.410.475 (6,51 MB en BF16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo no lingüístico) |
| Tipos de cuantizacion | No disponible (BF16 en la model card; sin ficheros GGUF ni safetensors publicados) |
| Idiomas soportados | No disponibles (el audio de ejemplo es en tamil, sin procesamiento de texto) |
| Licencia | MIT |
| Formato de pesos | No disponible (librería `numpy`, `allow_pickle=False`; el tamaño del repo es 0,0 GB) |

## Arquitectura y entrenamiento

La model card describe un sistema de percepción multimodal con tres vías sensoriales: visión 3D ("3D Visual Conductance"), audio no lingüístico a 16 kHz procesado directamente desde formas de onda, y un módulo mecánico denominado `clover_spine.c` que opera con 32 rotores a 1 kHz para medir "admitancia mecánica". Se menciona además un mecanismo de "absorción tensorial sin oráculo" con 7.815 flotantes y una compresión declarada de 369.825x, así como síntesis de AST de sentencias con enrutamiento en subespacios de `d_bus = 32`.

No se proporcionan datos sobre el conjunto de entrenamiento (número de tokens, composición, número de episodios o datos de refuerzo). Las cifras de rendimiento que aparecen en la model card (pureza del 96,76 % en consenso entre donantes, 3.500/3.500 tareas compuestas, aceleración de cristalización de 9,80x en el `gcd` de Euclides) son afirmaciones del autor sin publicación de metodología ni código de evaluación verificable en la información disponible.

## Capacidades

- Reconocimiento de objetos 3D sobre el conjunto COIL-20 (5/5 modos declarados, 100 % de pureza de vista).
- Reconocimiento de vistas laterales y traseras no vistas en el rango de 85 a 275 grados (30/30 según el autor).
- Clasificación de relaciones espaciales (5/5, 20/20) a partir de audio crudo a 16 kHz.
- Procesamiento de audio no lingüístico sin conversión a texto (0 cadenas de texto en el pipeline declarado).
- Discriminación mecánica entre fricción estática y paredes atornilladas con diferencia RGB nula.
- Detección de resonancias de muelle ocultas con bloqueo de fase de 2,3x a 5,0x más allá de los límites de fuerza estática.
- Descubrimiento de leyes físicas: ley de zona muerta de par en una palanca fijada, con compilación de una biblioteca `.so`.
- Síntesis de AST de sentencias y tareas compuestas (incluido `gcd`).
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingües ni modo de razonamiento explícito.

## Casos de uso

- Investigación en percepción encarnada: el modelo sirve como banco de pruebas para estudiar cómo un sistema de 3,4 M de parámetros puede inferir relaciones espaciales a partir de audio y visión sin supervisión textual, útil en laboratorios que trabajan en aprendizaje no obstruido.
- Reconocimiento de objetos 3D en robótica de bajo coste: con 6,51 MB en BF16, el modelo podría evaluarse en plataformas embebidas para clasificar objetos COIL-20 y orientaciones laterales/traseras, siempre que se validen de forma independiente las cifras declaradas.
- Análisis de vibraciones y diagnóstico mecánico: el módulo de 32 rotores a 1 kHz está pensado para distinguir fricción estática de uniones rígidas y detectar resonancias ocultas, un escenario típico de mantenimiento predictivo en bancos de ensayo.
- Descubrimiento de leyes físicas en entornos simulados: el caso de la palanca descentrada con zona muerta de par (R² = 0,999999) ejemplifica el uso del modelo para ajustar modelos físicos y compilar controladores a partir de datos de interacción.
- Procesamiento de audio no lingüístico en lenguas de bajos recursos: el pipeline declarado trabaja directamente sobre WAV en tamil sin transcripción, lo que permite experimentar con clasificación acústica en idiomas sin recursos de texto.
- Educación e investigación reproducible: al ser MIT y basarse en `numpy`, el modelo puede servir para reproducir experimentos de "unobstructed learning" en cursos de robótica o IA, aunque la ausencia de pesos publicados (repo de 0,0 GB) limita la reproducción real.
- Evaluación de compresión extrema de representaciones: el mecanismo declarado de absorción de 7.815 flotantes con compresión de 369.825x puede estudiarse como técnica de destilación de conocimiento en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las únicas cifras presentes son afirmaciones internas de la model card, sin comparación con modelos de referencia ni metodología pública:

| Afirmacion del autor | Valor declarado |
|---|---|
| Pureza de vista COIL-20 | 100,0 % (5/5 modos) |
| Reconocimiento de vistas no vistas (85-275 grados) | 100,0 % (30/30) |
| Relaciones espaciales desde audio 16 kHz | 5/5 (20/20) |
| Pureza de consenso entre donantes | 96,76 % |
| Tareas compuestas (incluido `gcd`) | 3.500/3.500 (100 %) |
| Aceleración de cristalización macro | 9,80x |
| Ajuste de la ley de palanca (R²) | 0,999999 |
| Lanzamientos fuera de alcance | 20/20 frente a 0/20 de las líneas base |

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 6,51 MB en BF16 para los pesos declarados, más el coste de los buffers de audio (16 kHz) y de la señal mecánica (32 rotores a 1 kHz), no cuantificado en la información disponible.
- GPU recomendadas: no disponible; por tamaño, el modelo es ejecutable en CPU y en cualquier GPU consumer, aunque no se especifican requisitos de cómputo ni dependencias nativas de CUDA.
- Cabe en GPU consumer: sí, por tamaño de pesos; la integración real depende del código C (`clover_spine.c`) y de la librería `numpy`.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; la librería declarada es `numpy` y el módulo mecánico es código C compilado a `.so`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada modelos comparables de la misma categoría (percepción encarnada multimodal de ~3,4 M de parámetros con audio y señal mecánica). Los modelos habituales de visión-lenguaje y audio-lenguaje (por ejemplo, familias de 1-8 B parámetros) no son comparables en tamaño, tarea ni interfaz.

## Limitaciones y advertencias

- Validación independiente inexistente: todas las cifras provienen de la model card del propio autor; no hay benchmarks públicos ni comparaciones con líneas base verificables.
- Pesos no publicados de forma verificable: el repositorio ocupa 0,0 GB y no se listan ficheros de pesos, por lo que la reproducibilidad no está garantizada.
- No es un modelo de lenguaje: no procesa texto, no tiene ventana de contexto y no soporta tool calling, agentes ni razonamiento multi-paso.
- Idiomas: el único dato es el uso de audio en tamil; no hay cobertura multilingüe declarada.
- Sesgos conocidos: no disponibles; el conjunto de evaluación se limita a COIL-20 y a una tarea de palanca sintética, lo que reduce la generalización a otros dominios.
- Riesgo de sobreajuste a los entornos de prueba: las métricas del 100 % en 30/30 y 20/20 son compatibles con escenarios muy controlados y no implican robustez en condiciones reales.
- Restricciones de licencia: MIT permite uso comercial, pero la ausencia de pesos y de documentación de entrenamiento impide auditar su procedencia.
- Dependencia de código nativo: el módulo `clover_spine.c` y la compilación de `libclover_discovered_lever.so` introducen riesgos de portabilidad y de seguridad en producción.
- Caveat para producción: no debe desplegarse en sistemas reales sin una revalidación completa de las afirmaciones de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Santhoshsathish94/Clover-Embodied-5Sense-3.4M
- Página del proyecto: https://cloverframework.com/unobstructed-learning/
- Repositorio GitHub: https://github.com/santhoshsathish94/clover-framework/tree/main/research/unobstructed-learning

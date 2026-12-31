# SuNR1sE364/Shirabe-1.1

## Resumen
Shirabe-1.1 es un modelo neuronal de generación de charts para juegos de ritmo, condicionado a audio en bruto y a una constante objetivo de chart (1.0–12.0), que devuelve charts jugables en formato `.aff`. Lo desarrolla el usuario SuNR1sE364 y se distribuye bajo licencia MIT en Hugging Face, con un repositorio de unos 0,3 GB. El problema que resuelve es la automatización del diseño de niveles rítmicos: en lugar de mapear notas de forma heurística, descompone la tarea en tres etapas especializadas sobre una rejilla alineada al beat de 24 ticks por beat y 96 ticks por barra.

La arquitectura es un pipeline heterogéneo de 86,62M parámetros totales que combina un frontend conformer congelado (`Rhythm-V3`, 1,11M), un planificador de sostenidos tipo Conformer con ventana desplazada y decodificador pointer (34,37M) y un transformer RoPE encoder-decoder de colocación global de song completa con vocabulario de 357 tokens (51,13M). Respecto a Shirabe-1, la versión 1.1 introduce fusión de onsets a 96 ticks, sustracción de eco comprometido, tokens estructurales explícitos de compás (`STRUCT_*`) con cabeza de predicción consciente de la SSM, atención Echo-Mirror local/lejana de doble canal y salvaguardas de jugabilidad física.

Es relevante porque muestra un caso poco habitual de modelado generativo musical restringido por restricciones físicas: el modelo no solo predice notas, sino que garantiza duraciones mínimas de sostenido, evita reconexiones de arco inferiores a 5 ms y equilibra la interacción entre manos, lo que lo hace directamente utilizable para generar contenido jugable y no meramente plausible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de tres etapas: Rhythm-V3 (conformer congelado), Sustain Planner (Conformer multi-escala con ventana desplazada y decodificador pointer) y Whole-Song Placement Transformer (encoder-decoder RoPE con attention Echo-Mirror) |
| Parametros totales | 86,62M (excluyendo extractores de características congelados: htdemucs y m-a-p/MERT-v1-95M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de atención local de 384 frames = 16 compases en el encoder del planificador; contexto global completo de la canción) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh, en |
| Licencia | MIT (pesos y código; Rhythm-V3 y los encoders de audio upstream siguen sus licencias respectivas) |
| Formato de pesos | PyTorch (`.pt`: `rhythm.pt`, `planner.pt`, `placement.pt`) |

## Arquitectura y entrenamiento
El modelo opera sobre una representación de audio alineada al beat con 24 ticks por beat y 96 ticks por barra. La rama acústica usa 96 frames por compás, extraídos con Demucs (`htdemucs`, 44,1 kHz, 4 stems) y STFT (`n_fft=2048`, `hop_length=256`); la rama semántica usa 48 frames por compás procedentes de `m-a-p/MERT-v1-95M` (24 kHz, capas ocultas 6, 9 y 12, con ventanas de 30 s y márgenes de 3 s). A ello se añaden meta-características (BPM local, fase de beat y compás, progreso de la canción, máscaras de validez de audio y la constante objetivo de chart) y una matriz de autosimilitud de audio (Audio-SSM) sin parámetros que produce similitud a nivel de compás, similitud a nivel de frase de 4 compases y un resumen estructural macro de 10 dimensiones.

La etapa 1 (`rhythm.pt`, 1,11M) es Rhythm-V3, un frontend congelado aportado por el colaborador Rosemoe que predice probabilidades de onset a 10 ms de resolución y densidad local de onsets condicionadas a la constante de chart; sus salidas se someten a peak-picking, snapping a la rejilla de beat y, opcionalmente, fusión entre compases de alta similitud (`--fuse-onsets`). La etapa 2 (`planner.pt`, 34,37M) planifica intervalos anónimos, sin pista ni color, de tipo Arc y Hold para toda la canción: usa un encoder con `d_model=384`, 6 cabezas y `dim_feedforward=1536`, con un stem de localización fina de 96 ticks por compás, un Conformer bidireccional local sobre 24 frames por compás con 4 capas (atención de ventana desplazada de 384 frames y kernel 15) y escalado lineal en longitud, más una rama global de canción completa, y un decodificador pointer. La etapa 3 (`placement.pt`, 51,13M) genera autoregresivamente tokens discretos de chart completo con un vocabulario de 357 tokens, 7 de ellos tokens causales `STRUCT_*` de nivel de compás (`NEW`, `LOC_1/2/4/8`, `ECHO_FAR`, `ECHO_VAR`), una cabeza `struct_head` de 22 dimensiones y atención Echo-Mirror de dos canales (rama local con retardos `[1, 2, 4, 8]` y rama far con Pre-RoPE Echo-Mirror).

No se dispone de información en la documentación proporcionada sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se emplearon fases de RLHF o DPO.

## Capacidades
- Generación de charts de juego de ritmo para canciones completas en formato `.aff`, condicionada a la constante objetivo de chart (rango 1.0–12.0).
- Predicción de onsets a nivel de frame (10 ms) con estimación de densidad local de onsets (etapa Rhythm-V3).
- Planificación global de intervalos sostenidos Arc y Hold, sin depender de pista ni color, antes de la colocación espacial.
- Refinamiento de onsets intra-span dentro de los sostenidos planificados.
- Generación autoregresiva de tokens discretos de chart completo con vocabulario de 357 tokens.
- Reconocimiento de estructura musical mediante la Audio-SSM: similitud por compás, similitud por frase de 4 compases y resumen estructural macro de 10 dimensiones, sin filtrar tokens futuros de chart.
- Planificación estructural explícita por compás mediante 7 tokens `STRUCT_*` causales.
- Restricciones de jugabilidad física integradas: duración mínima de sostenido de 150 ms para charts de BPM muy alto, guarda de suelo en el seguimiento de altura de ArcTap con desacoplamiento, guarda de rotación de reconexión de doble arco ≤ 5 ms y equilibrio a escala completa de interacción entre manos.
- Muestreo determinista por defecto en la etapa de colocación (`--place-temp 0.0`, `T=0.80`, `top_p=0.90`).
- Soporte multilingüe en la documentación (zh, en); las etiquetas de idioma del repo se refieren a la documentación, no a una capacidad de traducción del modelo.
- No consta soporte de tool calling, agentes, razonamiento multi-paso genérico, visión ni audio en el sentido de modelos de lenguaje multimodal.

## Casos de uso
- Generación automática de charts para juegos de ritmo tipo Arcaea: el modelo recibe el audio en bruto y una constante de dificultad (por ejemplo 10.5) y produce un `.aff` completo jugable, lo que permite a un desarrollador o a un creador de contenido obtener borradores de nivel para revisión humana en lugar de partir de una página vacía.
- Herramienta de previsualización para diseñadores de niveles: al ejecutar el pipeline sobre una canción candidata se obtiene un chart de referencia que el diseñador puede usar para decidir si la disposición rítmica del tema encaja con la dificultad objetivo antes de invertir trabajo manual.
- Aplicaciones de contenido generativo para usuarios finales: en un editor web o aplicación de escritorio, el usuario importa una canción y solicita un chart de dificultad personalizada; la etapa 2 planifica la estructura global y la etapa 3 coloca los tokens discretos bajo las guardas físicas, reduciendo la tasa de charts injugables.
- Investigación sobre generación musical condicionada por estructura: la Audio-SSM y los tokens `STRUCT_*` permiten estudiar cómo un modelo reconoce estribillos y repeticiones sin filtrar información futura del chart, un escenario útil para experimentos de modelado condicional y de planificación jerárquica.
- Evaluación de modelos de generación de charts frente a heurísticas: el repositorio incluye un CLI de inferencia que permite comparar el pipeline completo con líneas base basadas en detección de onsets y reglas de colocación sobre el mismo corpus de canciones.
- Integración en un pipeline de comunidad: el formato `.aff` es el formato nativo de determinados juegos de ritmo arcade, de modo que un servicio que reciba audios de la comunidad y devuelva `.aff` permite automatizar la producción de charts para tiendas o archivos de contenido.
- Análisis de jugabilidad y corrección asistida: las guardas de duración mínima de sostenido y de reconexión de arcos se pueden usar como filtros de validación para charts generados por otros sistemas, comprobando automáticamente restricciones físicas del juego.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el pipeline suma 86,62M parámetros, lo que sitúa la inferencia en el rango de pocos cientos de MB a unos 2 GB de VRAM según la precisión y la duración de la canción procesada; no disponible un desglose oficial de consumo.
- GPU recomendadas: no disponible; por el tamaño de los pesos, el modelo debería ejecutarse sin problemas en GPUs consumer como RTX 3060 o superiores, si bien se requiere además memoria para los extractores congelados (`htdemucs` y `m-a-p/MERT-v1-95M`), que dominan el consumo de RAM/VRAM frente a los pesos de Shirabe.
- Cabe en GPU consumer: previsiblemente sí en cualquier GPU con varios GB de VRAM; no disponible confirmación experimental.
- Opciones de despliegue: PyTorch con el CLI del repositorio `SuNR1sE364/shirabe`; no consta soporte de vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje con pesos GGUF).
- Latencia y throughput estimados: no disponible. El procesado de canciones completas es por definición de un solo paso de audio por inferencia, pero no se han publicado tiempos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shirabe-1.1 | 86,62M (pipeline) | Canción completa sobre rejilla de 96 ticks/compás | Pipeline de 3 etapas (conformer + transformer RoPE encoder-decoder) | MIT | Hugging Face (`SuNR1sE364/Shirabe-1.1`) |
| Shirabe-1 | no disponible | no disponible | Versión anterior de la misma familia; sin fusión de onsets a 96 ticks, sin tokens `STRUCT_*` ni atención Echo-Mirror | no disponible en la información proporcionada | Hugging Face (`SuNR1sE364/Shirabe-1`) |
| Otros modelos de chart generation | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para una comparativa más amplia con modelos de generación de charts de terceros.

## Limitaciones y advertencias
- Los datos de entrenamiento no están documentados en la información disponible, por lo que no se pueden evaluar sesgos derivados del corpus de canciones ni la cobertura de géneros musicales.
- Riesgo de alucinación estructural: al ser un modelo generativo autoregresivo, puede producir patrones de chart que no se correspondan con eventos rítmicos reales del audio; por ello incorpora guardas físicas y fusión de onsets, que no eliminan el problema.
- La generación está restringida al formato `.aff` y a la mecánica específica asociada a las constantes 1.0–12.0; no es transferible a otros juegos de ritmo sin adaptación.
- Una duración mínima de sostenido de 150 ms impuesta para charts de BPM muy alto implica que ciertos charts de dificultad extrema podrían no representarse con la fidelidad deseada.
- El número de descargas y likes del repositorio es 0 en el momento del registro, lo que indica un modelo reciente y sin validación comunitaria amplia.
- Licencia MIT para los pesos y el código de Shirabe, pero Rhythm-V3 (aportado por Rosemoe) y los encoders de audio upstream (`htdemucs`, `m-a-p/MERT-v1-95M`) están sujetos a sus propias licencias, cuyo cumplimiento debe verificarse antes de uso comercial.
- No consta documentación sobre precisión numérica, cuantizaciones soportadas ni sobre comportamiento con canciones fuera de los rangos de BPM o géneros vistos en entrenamiento.
- El muestreo determinista por defecto (`--place-temp 0.0`) reduce la diversidad de los charts generados; para generar variantes será necesario activar temperatura no nula, con el consiguiente aumento de riesgo de resultados físicamente inválidos.

## Enlaces
- Hugging Face: https://huggingface.co/SuNR1sE364/Shirabe-1.1
- Versión anterior, Shirabe-1: https://huggingface.co/SuNR1sE364/Shirabe-1
- Repositorio de código e inferencia CLI: https://github.com/SuNR1sE364/shirabe
- Colaborador de Rhythm-V3 (Rosemoe): https://github.com/Rosemoe
- Diagrama de arquitectura (referenciado en la model card): ./SHIRABE-1.1-architecture-en.png

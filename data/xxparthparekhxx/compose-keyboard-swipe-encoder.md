# xxparthparekhxx/compose-keyboard-swipe-encoder

## Resumen

Compose Keyboard Swipe Encoder es un codificador neuronal compacto diseñado específicamente para decodificar gestos de escritura por deslizamiento (swipe typing) en teclados Android. Lo desarrolla el autor independiente xxparthparekhxx como componente del proyecto Compose Keyboard, un IME de código abierto construido con Jetpack Compose. El modelo resuelve un problema clásico de los decodificadores geométricos: la imposibilidad de distinguir palabras que trazan la misma trayectoria sobre el teclado, como "put" frente a "putt" o "on" frente a "ion".

La arquitectura es una red convolucional temporal (TCN) de 633.697 parámetros que procesa una trayectoria de gesto de 64 puntos y emite 32 fotogramas de emisión CTC sobre 26 letras más el token blank. Su innovación principal es la agnosticidad de disposición: en lugar de aprender un parámetro por tecla, emite un patrón espacial bidimensional como 64 coeficientes coseno (DCT 8x8) que se muestrean en la posición (x, y) de cada tecla, de modo que los mismos pesos funcionan para cualquier disposición, tamaño de pantalla u orientación.

El modelo es relevante por su extrema eficiencia: 2,5 MB en fp32 con BatchNorm plegada, inferencia en Kotlin puro sin dependencias (430 líneas de código) y entrenamiento sobre aproximadamente 896.000 trazas reales del conjunto FUTO Swipe. Está pensado para ejecución en dispositivo (on-device) en móviles, sin necesidad de GPU ni servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional temporal (TCN) con bloques ConvNeXt-v2 y cabecera CTC |
| Parametros totales | 633.697 (634K) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de 64 puntos de trayectoria, salida de 32 fotogramas CTC |
| Tipos de cuantizacion | no disponible; pesos distribuidos en fp32 con BatchNorm plegada |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | binario plano personalizado (`swipe_encoder.bin`, magia "SWEN", float32 LE); lexico en texto TSV (`swipe_words.txt`) |

## Arquitectura y entrenamiento

La red recibe una trayectoria de gesto de 64 puntos remuestreada uniformemente en el tiempo. Las características de entrada se extraen mediante un filtro Savitzky-Golay de ventana 7 y orden 2 que produce 8 canales. Sobre ellos se aplica un stem `Conv1d(8, 128, kernel=5)` seguido de cinco bloques TCN con dilataciones 1, 2, 3, 5 y 8, cada uno con expansión 4, kernel 7 y la secuencia depthwise, BatchNorm, GLU, GRN y atención squeeze-and-excitation. Un adaptador `Conv1d(128, 256, kernel=2, stride=2)` reduce la dimensión temporal de 64 a 32, y dos cabeceras lineales producen los 64 coeficientes DCT (8x8) y una compuerta de intención lambda.

La decodificación se realiza con CTC, lo que permite modelar la duración del contacto del dedo sobre cada tecla y resolver ambigüedades geométricas que un decodificador por longitud de arco no puede distinguir. El entrenamiento emplea aproximadamente 896.000 gestos humanos reales del conjunto FUTO Swipe, complementados con co-aumentación de datos. La model card no especifica el uso de RLHF, DPO ni fases de ajuste posteriores. El modelo sigue la arquitectura descrita en el artículo de FUTO Swipe (Miller y Kostarevas, 2026), cuyo codificador tiene 635K parámetros.

## Capacidades

- Reconocimiento de gestos de deslizamiento sobre teclado y decodificación de la palabra trazada.
- Emisión de 32 fotogramas CTC sobre un alfabeto de 26 letras más blank.
- Representación espacial agnóstica de la disposición mediante 64 coeficientes coseno (DCT 8x8), reutilizable en cualquier layout, tamaño de pantalla u orientación reconstruyendo la matriz de base.
- Compuerta de intención (lambda) para discriminar gestos deliberados de trazos accidentales.
- Distinción de palabras con la misma trayectoria geométrica gracias a la semántica del token blank de CTC (por ejemplo "put" frente a "putt").
- Búsqueda léxica sobre un diccionario de 150.289 palabras con puntuaciones de frecuencia en escala logarítmica base 2.
- Inferencia en Kotlin puro sin dependencias, orientada a ejecución en dispositivo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales; su alcance es exclusivamente el reconocimiento de gestos de teclado.

## Casos de uso

- Teclados Android de código abierto: integración directa en Compose Keyboard como decodificador neuronal de deslizamiento, cargando los pesos desde el directorio de assets al arrancar la aplicación.
- Sustitución de decodificadores geométricos: reemplaza la familia SHARK² en aplicaciones existentes, aportando mejoras en palabras con letras repetidas o intermedias alineadas, con retroceso automático al decodificador geométrico si faltan los pesos.
- Teclados multidisposición: al reconstruir la matriz de base para cada layout (QWERTY, AZERTY, Dvorak), el mismo archivo de pesos sirve para todos los idiomas con alfabeto latino y todas las geometrías de pantalla.
- Aplicaciones de accesibilidad: entrada por deslizamiento en pantallas pequeñas o con precisión reducida del usuario, donde la compuerta de intención filtra trazos involuntarios.
- Investigación en interacción humano-máquina: base reproducible para experimentar con decodificación CTC frente a decodificación geométrica sobre el conjunto público FUTO Swipe.
- Dispositivos con recursos limitados: despliegue en móviles de gama baja y entornos sin conectividad, dado que el modelo ocupa 2,5 MB y no requiere aceleración por hardware.
- Prototipado de IME personalizados: el formato binario plano documentado y las 430 líneas de inferencia en Kotlin facilitan portar el codificador a otras plataformas o lenguajes.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test del conjunto FUTO Swipe Gesture Dataset. Ninguno está verificado de forma independiente.

| Metrica | Valor |
|---|---|
| Top-1 accuracy (diccionario enviado de 150K palabras) | 89,07 % |
| Top-3 accuracy (diccionario enviado de 150K palabras) | 93,98 % |
| Top-1 accuracy (diccionario mas palabras de test ausentes) | 92,00 % |
| Top-3 accuracy (diccionario mas palabras de test ausentes) | 97,07 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el escenario objetivo; el modelo está diseñado para ejecución en CPU de dispositivo móvil.
- GPU recomendadas: no disponibles ni necesarias; no se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en cualquier GPU de consumo y en móviles actuales: 2,5 MB de pesos en fp32, sin capas de normalización en el pase forward tras plegar BatchNorm.
- Opciones de despliegue: inferencia propia en Kotlin puro incluida en el repositorio del teclado; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| Compose Keyboard Swipe Encoder | 633.697 | TCN con CTC y coeficientes DCT agnósticos de layout | MIT | Hugging Face |
| Codificador de FUTO Swipe (Miller y Kostarevas, 2026) | 635K | Referencia del artículo; arquitectura equivalente | no disponible | no disponible |
| Decodificadores geométricos tipo SHARK² | no aplica (basados en reglas) | Remuestreo por longitud de arco y comparación de plantillas | variable | implementaciones abiertas diversas |

La comparación cuantitativa con alternativas neuronales de decodificación de deslizamiento no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés: el léxico enviado y el alfabeto de 26 letras están restringidos a ese idioma; otros idiomas con alfabeto latino requerirían un diccionario propio y, potencialmente, reentrenamiento.
- El alcance es exclusivamente el reconocimiento de gestos de teclado; no es un modelo de lenguaje y no genera texto libre, código ni razonamiento.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente; el repositorio registra cero descargas y cero likes en el momento de la consulta.
- El formato de pesos es personalizado y no estándar, lo que limita su uso fuera del ecosistema Compose Keyboard sin escribir un cargador propio.
- El rendimiento depende de la calidad del diccionario: la precisión Top-1 cae del 92,00 % al 89,07 % cuando faltan en el léxico palabras presentes en el test.
- No se documentan análisis de sesgos, robustez ante trazos atípicos, usuarios con temblor o gestos incompletos.
- La licencia MIT permite uso comercial, pero el modelo se distribuye sin garantías y sin soporte del autor.
- El tamaño del repositorio aparece como 0.0 GB, lo que puede indicar que los archivos no están efectivamente alojados o que la medición no se ha actualizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xxparthparekhxx/compose-keyboard-swipe-encoder
- Repositorio del teclado Compose Keyboard: https://github.com/xxparthparekhxx/keyboard
- Conjunto de datos FUTO Swipe: https://huggingface.co/datasets/futo-org/swipe.futo.org
- Artículo FUTO Swipe (Miller y Kostarevas, 2026): https://arxiv.org/abs/2606.25247

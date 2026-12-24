# webdpro/Vokusa-v1

## Resumen

Vokusa v1 es un modelo de síntesis de voz (text-to-speech) en inglés desarrollado por WebDPro Solutions, distribuido en formato ONNX y pensado para ejecución en CPU y en navegador (edge AI). Con 1.346.182 parámetros y un fichero de 1,48 MB en cuantización INT8, resuelve el problema de generar voz local sin GPU, sin servidor y sin enviar el texto fuera del dispositivo.

El modelo se entrenó por destilación a partir de un modelo open source de mayor tamaño y ofrece una única voz sintética (`heart`, mujer estadounidense). Se presenta como utilidad para dotar de voz a aplicaciones de IA, ya que incluye un servidor MCP y una API compatible con OpenAI que se conectan con Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, Codex y LM Studio.

Su relevancia actual reside en la combinación de tamaño mínimo (1,48 MB), velocidad (155× tiempo real en un solo hilo de CPU según las mediciones del autor) y latencia mediana de 33 ms por frase, frente a un modelo base de referencia que obtiene 4,50 de naturalidad automática y un 3,0% de palabras erróneas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card no describe la arquitectura interna; se distribuye como grafo ONNX con entradas `input_ids`, `voice` y `speed`) |
| Parametros totales | 1.346.182 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (1,48 MB) y fp32 (5,45 MB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/vokusa_int8.onnx`, `onnx/vokusa_fp32.onnx`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo: solo especifica la interfaz ONNX, con `input_ids` (int64, 1 × tokens, comenzando y terminando en 0), `voice` (int64, 1) y `speed` (float32, 1) como entradas, y `waveform` (float32, 1 × muestras, 24 kHz) como salida. La tokenización se realiza sobre símbolos de fonemas definidos en `vocab.json`, y la pronunciación de las palabras se resuelve con un diccionario (`lexicon_us.gz`); las palabras ausentes se infieren a partir de su ortografía.

El entrenamiento se hizo por destilación: Vokusa aprendió a partir de voz generada por un modelo open source de mayor tamaño, sin grabaciones de personas reales. La voz resultante es sintética. La model card indica que el modelo base obtiene 4,50 de naturalidad automática (UTMOS, escala 1–5) y un 3,0% de palabras erróneas sobre las mismas 300 frases de evaluación, frente a 4,29–4,30 y 3,5–3,4% en Vokusa, es decir, el modelo destilado es más claro en tamaño pero menos natural que su referencia.

## Capacidades

- Generación de voz en inglés a 24 kHz a partir de texto en fonemas, con control de velocidad mediante el parámetro `speed`.
- Cuantización INT8 y fp32 con calidad prácticamente idéntica: 3,5% frente a 3,4% de palabras erróneas y 4,29 frente a 4,30 de UTMOS.
- Generación por frases completas, con una función `stream()` que produce una frase tras otra a medida que están listas; no hay streaming dentro de una frase.
- Ejecución en CPU de un solo hilo (155× tiempo real en INT8) y en navegador mediante ONNX.
- Servidor MCP con dos herramientas: `speak(text, speed=1.0)`, que encola la locución para que las respuestas no se solapen, y `stop_speaking()`.
- API compatible con OpenAI en `http://127.0.0.1:8880/v1`, con modelo `vokusa` y voz `heart` (`POST /v1/audio/speech` devuelve WAV).
- Una única voz (`heart`, mujer estadounidense).
- No incluye capacidades de razonamiento, codigo, visión, audio-a-texto ni tool calling más allá del servidor MCP de voz.

## Casos de uso

- Lectura en voz alta de las respuestas de un asistente de código: mediante el servidor MCP, se instala en Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, Codex o LM Studio con un script (por ejemplo, `install.sh claude`) y se usa la instrucción `speak` para que cada respuesta se lea en el dispositivo local sin enviar texto a servicios externos.
- Privacidad y cumplimiento en aplicaciones sanitarias o jurídicas: al ejecutarse íntegramente en local (1,48 MB en INT8), el texto que se convierte en voz no sale del equipo, lo que facilita entornos con requisitos de confidencialidad.
- Locución de notificaciones o alertas en sistemas de escritorio y automatizaciones: el tamaño reducido y la latencia mediana de 33 ms por frase permiten generar avisos breves sin bloquear el proceso principal, usando la API local `/v1/audio/speech`.
- Ejecución en dispositivos sin GPU, como Raspberry Pi, portátiles antiguos o navegadores (edge AI): el modelo funciona en CPU y el demo web descarga un diccionario de 1,5 MB y un runtime de unos 15 MB antes de comprimir, sin requisitos de servidor.
- Aplicaciones de accesibilidad en la web: integración del grafo ONNX en el navegador para leer contenido de la página, con el texto procesado en el cliente y sin backend de inferencia.
- Generación de voz para prototipos y pruebas de interfaz de voz: con 1 voz y 24 kHz de salida, permite validar flujos de conversación o agentes por voz antes de contratar, con menos de 1,5 MB de huella en el paquete.
- Doblaje o locución sintética de contenido en inglés generado por agentes: la función `stream()` encola frases para reproducirlas conforme se generan, lo que encaja con respuestas iterativas de un modelo de lenguaje.

## Benchmarks y rendimiento

Mediciones del autor sobre 300 frases en inglés no usadas en entrenamiento, en un portátil Apple M5:

| Metrica | INT8 | fp32 |
|---|---|---|
| Tamano del fichero | 1,48 MB | 5,45 MB |
| Porcentaje de palabras erróneas por reconocedor de voz | 3,5% | 3,4% |
| UTMOS (naturalidad automatica, 1 a 5) | 4,29 | 4,30 |
| Velocidad en un hilo de CPU | 155× tiempo real | 148× tiempo real |
| Tiempo mediano por frase completa | 33 ms | 35 ms |
| Tiempo por frase, percentil 95 | 67 ms | 69 ms |

Referencia del modelo del que se destiló: 4,50 de naturalidad y 3,0% de palabras erróneas sobre las mismas frases. El autor indica que estas puntuaciones son automáticas y que no se ha realizado una prueba de escucha con personas.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU. Huella en disco de 1,48 MB (INT8) o 5,45 MB (fp32); el demo en navegador añade un diccionario de 1,5 MB y un runtime de unos 15 MB antes de compresión.
- GPU recomendadas: ninguna; no requiere GPU ni servidor dedicado.
- Ejecución en GPU de consumo: sí, cabe en cualquier máquina, incluidos portátiles antiguos y teléfonos, aunque el autor advierte de que son más lentos que el Apple M5 donde se midió.
- Despliegue: ONNX Runtime (Python con `onnxruntime`, `numpy`, `regex`, `huggingface_hub`), navegador vía ONNX, servidor MCP (`vokusa_mcp.py`) y API compatible con OpenAI (`~/.vokusa/vokusa-api`); instalación mediante `install.sh` para `claude`, `claude-code`, `cursor`, `vscode`, `windsurf`, `codex`, `lmstudio`, `api` o `all`.
- Latencia y throughput: 155× tiempo real en un hilo de CPU en INT8, 33 ms medianos y 67 ms en el percentil 95 por frase completa (Apple M5); el autor no aporta cifras en móviles u ordenadores antiguos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vokusa v1 (WebDPro Solutions) | 1.346.182 | No disponible | 4,29 UTMOS, 3,5% palabras erróneas (INT8), 33 ms mediano por frase | Apache 2.0 | Hugging Face, ONNX, MCP y API local |
| Modelo open source del que se destiló | No disponible | No disponible | 4,50 UTMOS, 3,0% palabras erróneas sobre las mismas 300 frases | No disponible en la model card | No disponible |
| Otras alternativas de TTS open source | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo inglés y una única voz (`heart`, mujer estadounidense).
- Puede sonar más plano que una persona, sobre todo en frases largas o con carga emocional.
- Riesgo de pronóstico incorrecto en nombres propios, palabras raras y abreviaturas poco habituales; las palabras que no están en el diccionario se convierten en fonemas por inferencia ortográfica.
- Genera audio frase a frase; no hay streaming dentro de una frase.
- Las métricas son automáticas (UTMOS y reconocedor de voz) y no se ha realizado un test de escucha con personas, por lo que la calidad percibida está sin validar.
- La voz es sintética y no procede de grabaciones de personas reales; el autor pide indicar a los oyentes que escuchan voz sintética y no usarla para engañar.
- Licencia Apache 2.0, que permite uso comercial; los créditos de terceros están en el fichero `NOTICE`.
- No se describe la arquitectura interna ni la longitud de contexto, lo que dificulta evaluar el comportamiento en textos largos o con entradas atípicas.

## Enlaces

- Hugging Face: https://huggingface.co/webdpro/Vokusa-v1
- Demo en navegador: https://huggingface.co/spaces/webdpro/Vokusa
- Muestra de audio: https://huggingface.co/webdpro/Vokusa-v1/resolve/main/samples/01.wav
- Script de instalación: https://huggingface.co/webdpro/Vokusa-v1/resolve/main/install.sh
- Repo del modelo (ficheros): https://huggingface.co/webdpro/Vokusa-v1/tree/main
- Paper: no disponible
- Blog técnico: no disponible

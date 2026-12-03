# Suarify/kucing-tts-seri-0.1

## Resumen

Kucing TTS Seri es un modelo de síntesis de voz (text-to-speech) en malayo desarrollado por Suarify, un proyecto independiente con sede en Malasia. Se trata de la voz femenina "Seri" dentro de la serie Kucing TTS, distribuida como un modelo ONNX cuantizado a int8 de tan solo 8,46 MB, lo que lo convierte en una opción extremadamente ligera para despliegue en entornos con recursos limitados, incluidos navegadores y dispositivos de borde.

El modelo se apoya en StyleTTS 2, una arquitectura de TTS de última generación que combina un codificador de estilo, un decodificador basado en difusión y un discriminador adversarial para generar habla natural con control de prosodia. La versión 0.1 de Seri incorpora dos correcciones respecto a iteraciones previas: un ajuste al alza del tono (pitch) para alinearse con el objetivo de entrenamiento y la corrección de la pronunciación de la palabra "setengah", eliminando la /h/ final.

La relevancia de este modelo radica en su especialización: cubre un idioma con escasa representación en el ecosistema TTS open source (el malayo) y lo hace con un peso mínimo y licencia Apache-2.0, lo que facilita su integración en aplicaciones comerciales y su ejecución local sin dependencia de servicios en la nube. El repositorio incluye el modelo cuantizado, el módulo G2P (grafema a fonema), la configuración y el código de inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | StyleTTS 2 (text-to-speech con codificador de estilo y decodificador por difusión) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto textual) |
| Tipos de cuantización | int8 (pesos cuantizados en `onnx/model_quantized.onnx`) |
| Idiomas soportados | malayo (ms) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (modelo cuantizado int8) |

## Arquitectura y entrenamiento

El modelo emplea StyleTTS 2, una arquitectura de síntesis de voz que descompone el habla en contenido lingüístico y estilo acústico mediante un codificador de estilo y un decodificador generativo basado en difusión. Esta aproximación permite generar habla con prosodia natural y control sobre características como el tono y la expresividad, superando a los sistemas TTS clásicos de concatenación o los basados únicamente en modelos autorregresivos.

El repositorio incluye un módulo G2P específico para malayo, encargado de convertir el texto de entrada en representaciones fonéticas antes de la síntesis. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del corpus, ni sobre si se aplicaron técnicas de RLHF o ajuste fino con preferencias humanas. La model card menciona únicamente que esta versión eleva el pitch para alinearse con el objetivo de entrenamiento y corrige la pronunciación de "setengah", lo que sugiere un proceso iterativo de ajuste sobre voces previas de la serie.

## Capacidades

- Síntesis de voz (text-to-speech) en malayo a partir de texto escrito.
- Voz femenina suave con pitch ajustado al objetivo de entrenamiento.
- Conversión grafema-fonema (G2P) integrada para el malayo.
- Generación de audio a partir de frases de entrada mediante una API Python sencilla (`Kucing(...)`).
- Ejecución local en CPU gracias al formato ONNX cuantizado int8.
- Despliegue en navegador mediante demo web (Space de Hugging Face).
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- **Locución para aplicaciones de accesibilidad en malayo**: el modelo puede convertir texto a voz para lectores de pantalla y asistentes de accesibilidad dirigidos a hablantes de malayo, con un peso de 8,46 MB que permite incluirlo en aplicaciones móviles sin inflar el tamaño del binario.
- **Generación de audiolibros y contenido narrado**: permite sintetizar fragmentos de texto largo por lotes, generando pistas de audio con una voz femenina consistente; la licencia Apache-2.0 facilita su uso en publicaciones comerciales.
- **Sistemas de respuesta por voz (IVR) en malayo**: integrable en centralitas telefónicas o asistentes de atención al cliente que necesiten respuestas pregrabadas dinámicas en malayo, ejecutándose en servidores modestos o incluso en el dispositivo.
- **Prototipado rápido de interfaces de voz**: desarrolladores que construyen asistentes conversacionales en malayo pueden usar el modelo para validar flujos de voz sin depender de APIs de terceros ni de costes por carácter.
- **Demostraciones y material educativo**: útil para generar ejemplos de pronunciación en malayo en plataformas de aprendizaje de idiomas, con la posibilidad de corregir pronunciaciones concretas como "setengah".
- **Integración en el navegador**: gracias al formato ONNX y su reducido tamaño, puede ejecutarse del lado del cliente en aplicaciones web (por ejemplo, mediante ONNX Runtime Web), evitando enviar texto a servidores externos y preservando la privacidad.
- **Investigación en TTS de bajos recursos**: sirve como punto de partida para experimentos de ajuste fino o comparación de arquitecturas StyleTTS 2 en idiomas con pocos recursos, dado su tamaño manejable y su licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: inferior a 1 GB; el modelo cuantizado int8 pesa 8,46 MB, por lo que la huella de memoria es mínima y la mayor parte del consumo proviene del runtime de ONNX y del procesamiento de audio.
- **GPU recomendadas**: no requiere GPU; funciona en CPU. Cualquier GPU moderna (RTX 3060 o superior, A100, H100) aceleraría la inferencia, pero no es necesaria.
- **Compatibilidad con GPU de consumo**: sí, cabe holgadamente en cualquier GPU de consumo e incluso en dispositivos de borde y navegadores.
- **Opciones de despliegue**: ONNX Runtime (Python, C++, Web), el paquete `kucing` proporcionado por el autor, y el Space de demostración en Hugging Face. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- **Latencia y throughput estimados**: no disponibles en la información proporcionada; dado el tamaño del modelo, se espera una latencia baja en CPU, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Idioma | Arquitectura | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kucing TTS Seri 0.1 | Malayo | StyleTTS 2 (ONNX int8) | 8,46 MB | Apache-2.0 | Hugging Face |
| Piper TTS (voces malayas) | Malayo (entre otros) | VITS | Variable (decenas de MB) | MIT / GPL según voz | GitHub, Hugging Face |
| Coqui TTS (modelos multilingües) | Multilingüe | VITS, Tacotron, etc. | Variable (cientos de MB) | MPL-2.0 / según modelo | GitHub, Hugging Face |
| StyleTTS 2 (modelo base) | Inglés principalmente | StyleTTS 2 | Cientos de MB | MIT | GitHub, Hugging Face |

La comparación con Piper y Coqui es aproximada: ambos son frameworks TTS con soporte de múltiples idiomas y voces, pero no existe una voz malaya de referencia directa con la que contrastar métricas objetivas en la información disponible. El principal diferenciador de Kucing TTS Seri es su tamaño extremadamente reducido y su especialización exclusiva en malayo.

## Limitaciones y advertencias

- **Idioma único**: solo soporta malayo; no se ha documentado capacidad multilingüe ni cambio de idioma.
- **Voz única**: es una voz femenina concreta ("Seri"); no se documentan variantes de hablante ni control de emociones más allá del estilo propio del modelo.
- **Riesgo de alucinación acústica**: como todo modelo generativo de voz, puede producir artefactos, prosodia incorrecta o pronunciaciones erróneas en palabras no vistas durante el entrenamiento, especialmente en préstamos léxicos o nombres propios.
- **Datos de entrenamiento no documentados**: se desconoce la composición del corpus, lo que impide evaluar sesgos dialectales o de género en la pronunciación.
- **Sesgos potenciales**: al ser una voz sintética entrenada con datos no especificados, puede reflejar sesgos de prosodia o entonación del corpus original; no se aporta información al respecto.
- **Licencia Apache-2.0**: permite uso comercial y modificación, pero el autor solicita atribución a Suarify (suarify.my) y que se indique que el habla es sintética.
- **Madurez**: versión 0.1 con 52 descargas y sin likes; no hay evidencia de validación en producción ni benchmarks publicados.
- **Formato ONNX cuantizado**: la cuantización int8 puede degradar ligeramente la calidad respecto a los pesos originales en precisión completa, aunque no se aportan comparativas.
- **Sin soporte de texto largo documentado**: no se especifica el comportamiento en entradas de varias frases ni la gestión de pausas o segmentación.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Suarify/kucing-tts-seri-0.1)
- [Demo web en Hugging Face Spaces](https://huggingface.co/spaces/Suarify/kucing-tts-web)
- [Sitio del autor: suarify.my](https://suarify.my)

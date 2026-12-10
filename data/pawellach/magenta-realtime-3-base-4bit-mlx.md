# PawelLach/magenta-realtime-3-base-4bit-mlx

## Resumen

Magenta RealTime 3 Base 4-bit MLX es una conversión comunitaria del modelo `google/magenta-realtime-3` de Google DeepMind, publicada por el usuario PawelLach. Se trata de una cuantización a 4 bits del checkpoint original en 8 bits (`mrt3_base.mlxfn`), pensada para ejecutarse localmente en Macs con Apple Silicon mediante la aplicación Hello A2A. El modelo resuelve una tarea de audio-a-audio: escucha una pista o instrumento de entrada y genera un acompañamiento musical en tiempo real.

La relevancia de esta conversión es práctica: reduce el coste computacional de la inferencia original, pasando de una media de 46,3 ms por fotograma de audio de 40 ms (8 bits) a 27,9 ms por fotograma (4 bits) en un Mac con chip M5 y 16 GB de memoria unificada. Esto acerca la generación musical en tiempo real a hardware de consumo Apple, sin necesidad de GPUs dedicadas.

El modelo base es propiedad de Google DeepMind y se distribuye bajo licencia Creative Commons Attribution 4.0. La conversión mantiene esa misma licencia y conserva las notas y términos originales dentro del paquete ZIP. No se dispone de información sobre arquitectura interna, número de parámetros ni longitud de contexto en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de audio-a-audio; el autor menciona un "single-pass graph" y un encoder SpectroStream) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine, en grupos de 64 (148 conjuntos de pesos constantes recuantizados) |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | CC BY 4.0 |
| Formato de pesos | `.mlxfn` (formato MLX) y `.safetensors` para el estado; empaquetado como ZIP (`mrt3_m5_4bit_g64.zip`) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la documentación proporcionada. El autor describe el proceso de conversión: partiendo del checkpoint de 8 bits `mrt3_base.mlxfn` de la release `mrt3-3.0.0`, se recuantizaron 148 conjuntos de pesos de matriz constantes a valores afines de 4 bits en grupos de 64, usando MLX 0.32.1, y se exportó el grafo de una sola pasada ("single-pass graph"). La aplicación Hello A2A reutiliza sus recursos existentes de encoder SpectroStream y MusicCoCa.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO. El modelo base es un modelo de audio generativo en tiempo real desarrollado por Google DeepMind, orientado a la generación de acompañamiento musical a partir de una señal de audio de entrada.

## Capacidades

- Generación de audio a audio: recibe una pista o instrumento y genera un acompañamiento musical.
- Funcionamiento en tiempo real: procesa fotogramas de audio de 40 ms con latencias medidas por debajo de 33 ms en el percentil 95 (en un M5 con 16 GB).
- Ejecución local en Apple Silicon mediante la aplicación Hello A2A.
- Modo "Mirror" (Classic Mirror) disponible en la exportación de 4 bits, que puede afectar a la música generada.
- Integración con los recursos de encoder SpectroStream y MusicCoCa de Hello A2A.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, texto, visión ni multilingüismo.

## Casos de uso

- Acompañamiento musical en directo: un guitarrista puede tocar y el modelo genera una línea de bajo u otro acompañamiento en tiempo real, gracias a la latencia inferior a 33 ms por fotograma medida en el M5.
- Producción musical en local sin GPU dedicada: músicos con un Mac Apple Silicon pueden generar acompañamientos sin depender de servicios en la nube, usando la app Hello A2A y el modelo cuantizado a 4 bits.
- Prototipado rápido de ideas musicales: el modelo permite escuchar variaciones de acompañamiento sobre una pista de entrada en cuestión de segundos, lo que facilita iterar sobre arreglos.
- Educación musical interactiva: un estudiante puede practicar con un acompañamiento generado que responde a su interpretación, con la ventaja de que todo se ejecuta localmente.
- Investigación en generación musical: sirve como punto de partida para experimentar con cuantizaciones y modos de precisión, ya que el autor documenta métricas comparativas entre 8 y 4 bits.
- Demostraciones y talleres: al caber en un Mac de 16 GB de memoria unificada, es viable montar demos en portátiles sin infraestructura adicional.
- Integración en flujos creativos con Hello A2A: el modelo se selecciona desde el desplegable de la app, lo que permite alternar entre el modelo base y esta versión cuantizada según la necesidad de velocidad o calidad.

## Benchmarks y rendimiento

El autor publica tiempos de inferencia por fotograma de audio de 40 ms, medidos en un Mac con chip M5 y 16 GB de memoria unificada, con el encoder de audio activo y generando bajo para la misma entrada de guitarra. Se excluye la latencia del dispositivo y el arranque. La calidad musical no se evaluó formalmente.

| Version | Fotogramas medidos | Media | Percentil 95 |
|---|---:|---:|---:|
| Original 8-bit, single pass | 244 | 46,3 ms | 49,3 ms |
| Esta exportación 4-bit | 1.499 | 27,9 ms | 32,5 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo de audio.

## Requisitos de hardware

- Memoria: el autor reporta funcionamiento en un Mac con chip M5 y 16 GB de memoria unificada. El tamaño del repositorio es de 1,4 GB, lo que da una idea del espacio en disco necesario.
- GPU recomendadas: Apple Silicon (el autor cita expresamente un M5). No se documentan requisitos para GPUs NVIDIA o AMD.
- ¿Cabe en GPU de consumo? La información disponible solo confirma Apple Silicon; no hay datos sobre GPUs de consumo tipo RTX.
- Opciones de despliegue: la aplicación Hello A2A de Google (versión 3.0.0) sobre macOS con Apple Silicon, usando el runtime MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato `.mlxfn`.
- Latencia y throughput: media de 27,9 ms y percentil 95 de 32,5 ms por fotograma de 40 ms en el M5 citado, frente a 46,3 ms y 49,3 ms del modelo original en 8 bits.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Latencia (fotograma 40 ms) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Magenta RealTime 3 Base 4-bit MLX (esta versión) | no disponible | no disponible | 27,9 ms media / 32,5 ms p95 (M5) | CC BY 4.0 | Hugging Face, vía Hello A2A |
| Magenta RealTime 3 Base 8-bit (original de Google) | no disponible | no disponible | 46,3 ms media / 49,3 ms p95 (M5) | CC BY 4.0 | Hugging Face, vía Hello A2A |

No se dispone de información sobre otros modelos comparables de audio-a-audio en tiempo real en la documentación proporcionada.

## Limitaciones y advertencias

- Conversión comunitaria no oficial: no está publicada por Google DeepMind, aunque parte de sus pesos y respeta la licencia original.
- La calidad musical no se evaluó formalmente; el autor solo mide tiempos de inferencia.
- La precisión y el modo Mirror pueden afectar a la música generada, según advierte el propio autor.
- Dependencia de la aplicación Hello A2A y de macOS con Apple Silicon; no es un formato portable a otros runtimes.
- No hay información sobre sesgos, alucinaciones (en el sentido de audio generado incoherente) ni limitaciones idiomáticas.
- Licencia CC BY 4.0: permite uso comercial con atribución a Google DeepMind y al autor de la conversión; conviene revisar los términos originales enlazados en la model card.
- El modelo base es de 2026 y la conversión se publicó en diciembre de 2026; el ecosistema de herramientas puede evolucionar.
- Verificar la integridad de la descarga con el SHA-256 indicado (`56e9346cb8ed891a595d21646151397d4affec0722e558ee1bb8d858e758e2fa` para el ZIP) antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PawelLach/magenta-realtime-3-base-4bit-mlx
- Modelo base original: https://huggingface.co/google/magenta-realtime-3
- Términos de uso del modelo original: https://huggingface.co/google/magenta-realtime-3#terms-of-use
- Aplicación Hello A2A: https://magenta.withgoogle.com/mrt3
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/

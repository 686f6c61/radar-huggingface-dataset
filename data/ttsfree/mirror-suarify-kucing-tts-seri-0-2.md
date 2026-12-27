# ttsfree/mirror-suarify-kucing-tts-seri-0.2

## Resumen

Mirror sin modificaciones del modelo de síntesis de voz Suarify/kucing-tts-seri-0.2, publicado por el usuario ttsfree para que los archivos de runtime que consume la aplicación TTSFree4U (https://ttsfree4u.vercel.app) sigan disponibles si el repositorio original se mueve o desaparece. No aporta pesos nuevos ni licencia adicional: todos los derechos permanecen en los autores originales y la licencia declarada en la model card del origen es Apache-2.0.

El repositorio contiene un único artefacto, `onnx/model_quantized.onnx`, de 8.461.859 bytes (aproximadamente 8,5 MB), verificado por SHA-256 contra la revisión fijada `6dc6492ce3b0930747695176c892714dc3e4c42b` del repositorio de origen. Por el nombre y el linaje declarado (Kucing TTS), se trata de un modelo TTS cuantizado para malayo, pero la model card del mirror no documenta arquitectura, número de parámetros, frecuencia de muestreo ni idiomas de forma explícita.

Su relevancia es de infraestructura más que de investigación: es un espejo de disponibilidad para un modelo pequeño de TTS en malayo con linaje declarado Apache-2.0 (Suarify; audio sintético de profesor generado con Chatterbox Multilingual MIT, ascendencia Paradee/Kokoro Apache-2.0 y audio de referencia de Kitten TTS solo como referencia), lo que facilita despliegues ligeros en CPU o dispositivos de borde mediante ONNX Runtime.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS; no se documenta en la model card del mirror) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (no aplica a un modelo TTS en el sentido habitual) |
| Tipos de cuantización | Sí: el único artefacto publicado es `onnx/model_quantized.onnx`; no se especifica el esquema de cuantización |
| Idiomas soportados | Malayo (según la nota de licencia: "Kucing TTS weights and Malay G2P"); no se listan más idiomas |
| Licencia | Apache-2.0 (card del origen); el mirror no añade licencia nueva |
| Formato de pesos | ONNX cuantizado (`onnx/model_quantized.onnx`) |

## Arquitectura y entrenamiento

La model card del mirror no describe la arquitectura del modelo: no indica si es un modelo basado en difusión, flow matching, GAN o un pipeline tipo Kokoro/Paradee, ni detalla capas, parámetros o tamaño del vocabulario. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO (poco habituales en TTS).

Lo único documentado son las notas de atribución de licencia de TTSFree4U: los pesos de Kucing TTS y el G2P para malayo son Apache-2.0 (Suarify); el audio sintético de profesor proviene de Chatterbox Multilingual (MIT) y de la ascendencia Paradee/Kokoro (Apache-2.0); el audio de referencia de Kitten TTS se usó solo como referencia. Además, el frontend de malayo incrusta un léxico G2P de malayo bajo CC BY-SA 4.0 (WikiPron/Wiktionary), con aviso en `src/lib/tts/ms-frontend/NOTICE`. No se reporta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Síntesis de voz (text-to-speech) en malayo, según la nota de licencia del repositorio de origen.
- Conversión de grafemas a fonemas (G2P) para malayo mediante el frontend incluido en la aplicación que consume el modelo.
- Ejecución mediante ONNX Runtime, lo que permite inferencia en CPU y en dispositivos sin GPU dedicada.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo de razonamiento extendido (etiquetas think).
- No se documenta soporte multilingüe más allá del malayo.
- No se documenta control de emociones, clonación de voz ni elección de hablantes más allá de "las voces" mencionadas genéricamente para TTSFree4U.

## Casos de uso

- Lectura en voz alta de contenido web en malayo: el modelo puede integrarse en un frontend que envíe texto al pipeline de G2P y sintetice audio con ONNX Runtime, con un coste de cómputo muy bajo gracias a los 8,5 MB del artefacto cuantizado.
- Accesibilidad para usuarios con discapacidad visual en aplicaciones en malayo: al ser un modelo pequeño y ejecutable en CPU, puede incrustarse en clientes de escritorio o móviles sin depender de APIs en la nube.
- Narración de avisos y notificaciones en sistemas de megafonía o kioscos: la inferencia local en ONNX elimina la latencia de red y permite generar frases cortas bajo demanda.
- Prototipado de asistentes de voz en malayo: útil para investigadores que necesitan un TTS Apache-2.0 con linaje limpio para pruebas de extremo a extremo (ASR + LLM + TTS) sin restricciones de licencia comercial.
- Generación de audio para contenidos educativos en malayo: el modelo puede producir locuciones para cursos o material didáctico en lotes, ejecutándose en servidores sin GPU.
- Espejo de respaldo en producción para TTSFree4U: el propio propósito declarado del repositorio es servir como copia verificada por SHA-256 si el repositorio de origen deja de estar disponible, garantizando continuidad del servicio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el artefacto ONNX cuantizado ocupa 8,46 MB, por lo que cabe holgadamente en memoria de cualquier equipo.
- GPU recomendadas: no se requieren; cualquier GPU con soporte de ONNX Runtime (por ejemplo, RTX 3060 o superior) aceleraría la inferencia, pero no es necesaria.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer e incluso en CPU sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime (Python, C++, JavaScript/WebAssembly); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS en formato ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Suarify/kucing-tts-seri-0.2 (y este mirror) | TTS | 8,46 MB (ONNX cuantizado) | Malayo | Apache-2.0 | Hugging Face |
| Chatterbox Multilingual | TTS | No disponible | Multilingüe | MIT (según notas de atribución) | No disponible en esta ficha |
| Kokoro / Paradee | TTS | No disponible | No disponible | Apache-2.0 (según notas de atribución) | No disponible en esta ficha |
| Kitten TTS | TTS | No disponible | No disponible | No disponible | No disponible en esta ficha |

Los modelos de la tabla se citan porque aparecen en las notas de atribución como linaje o fuente de audio sintético; no se dispone de sus especificaciones completas en la información proporcionada para una comparación numérica rigurosa.

## Limitaciones y advertencias

- La model card no documenta arquitectura, parámetros, frecuencia de muestreo ni calidad subjetiva (MOS); cualquier evaluación de calidad requiere probar el modelo directamente.
- El idioma soportado parece limitado al malayo; no se garantiza un comportamiento correcto con texto en castellano u otros idiomas.
- El léxico G2P incrustado en el frontend de la aplicación consume se distribuye bajo CC BY-SA 4.0 (WikiPron/Wiktionary), lo que introduce obligaciones de atribución y compartición derivadas de esa parte concreta, distinta de la licencia Apache-2.0 de los pesos.
- El mirror no añade garantías ni licencia propia; los derechos y responsabilidades recaen en los autores originales del repositorio Suarify/kucing-tts-seri-0.2.
- Riesgo de alucinación o artefactos de audio: no documentado; en TTS cuantizados es habitual esperar degradación de calidad respecto al modelo original en precisión completa, pero no hay datos al respecto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y un tamaño de 0,0 GB reportado por la plataforma, coherente con un único archivo de 8,46 MB; no hay evidencia de uso comunitario ni de mantenimiento continuado.
- No se documenta pipeline de la plataforma ("pipeline: no disponible"), por lo que la integración debe hacerse manualmente con ONNX Runtime.

## Enlaces

- Repositorio del mirror en Hugging Face: https://huggingface.co/ttsfree/mirror-suarify-kucing-tts-seri-0.2
- Repositorio original: https://huggingface.co/Suarify/kucing-tts-seri-0.2
- Aplicación consumidora: https://ttsfree4u.vercel.app
- Revisión fijada del origen: `6dc6492ce3b0930747695176c892714dc3e4c42b`

# ttsfree/mirror-rhasspy-piper-voices

## Resumen

`mirror-rhasspy-piper-voices` es un espejo (mirror) sin modificaciones del repositorio de voces de síntesis de voz `rhasspy/piper-voices`, mantenido por el usuario `ttsfree` para garantizar la disponibilidad de los ficheros de runtime que consume el servicio TTSFree4U (https://ttsfree4u.vercel.app) si el repositorio original se mueve o desaparece. No se trata de un modelo entrenado por el autor del repositorio, sino de una copia de ficheros ONNX y sus ficheros de configuración JSON asociados, verificados por SHA-256 contra dos revisiones fijadas del origen (`6992629d6fdfcf57cbf19cae34e747a532a390f6` y `6f75de497640247e030d7607ac2a5fe335b6f8e9`).

El paquete contiene voces de Piper, el sistema de TTS neuronal ligero de Rhasspy, en formato ONNX. Cada voz se distribuye como un fichero `.onnx` (que puede oscilar entre unos 28 MB en calidad `x_low` y unos 77 MB en calidad `medium`) acompañado de un `.onnx.json` con los metadatos del modelo (fonemas, parámetros de síntesis, etc.). El repositorio completo ocupa 6,0 GB e incluye, según la model card, voces para decenas de idiomas y variantes regionales como afrikáans, árabe, búlgaro, bengalí, catalán, checo, galés, alemán, griego, español (España y México), estonio, euskera, entre otros.

La relevancia de este repositorio es de disponibilidad y trazabilidad: al fijar revisiones concretas y publicar los hashes SHA-256 de cada fichero, permite reproducir el conjunto exacto de voces que emplea un servicio de TTS en producción y auditar su procedencia. Es un artefacto de infraestructura, no un modelo de lenguaje; su utilidad principal es para desarrolladores que despliegan Piper y necesitan una fuente estable de voces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Piper (TTS neuronal, ficheros ONNX) — arquitectura interna no detallada en la informacion disponible |
| Parametros totales | no disponible (depende de cada voz; ficheros ONNX de ~28 MB a ~77 MB) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (ficheros ONNX; calidades `x_low` y `medium` por voz) |
| Idiomas soportados | Multiples: af_ZA, ar_JO, bg_BG, bn_BD, ca_ES, cs_CZ, cy_GB, de_DE, el_GR, es_ES, es_MX, et_EE, eu_ES, entre otros (lista no completa en la informacion disponible) |
| Licencia | mit (según la model card; derechos de los autores originales) |
| Formato de pesos | ONNX (`.onnx`) con configuración `.onnx.json` |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna ni el proceso de entrenamiento de las voces; se limita a distribuir los ficheros de runtime de Piper en formato ONNX junto con sus ficheros JSON de configuración. Cada voz se ofrece en calidades como `x_low` (ficheros de unos 28 MB) y `medium` (ficheros de unos 63 a 77 MB), lo que sugiere modelos ligeros pensados para síntesis en tiempo real en CPU o dispositivos con recursos limitados.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de ajuste (RLHF, DPO u otras) en la información proporcionada. El autor del espejo no ha entrenado ni modificado los modelos: la model card indica explícitamente que es un mirror "unmodified" y que todos los derechos permanecen en los autores originales de `rhasspy/piper-voices`. La verificación se realiza mediante SHA-256 de cada fichero frente a las revisiones fijadas del repositorio origen.

## Capacidades

- Conversión de texto a voz (TTS) para múltiples idiomas y variantes regionales (afrikáans, árabe, búlgaro, bengalí, catalán, checo, galés, alemán, griego, español de España y de México, estonio, euskera, entre otros).
- Voces con calidades diferenciadas (`x_low`, `medium`) que permiten elegir entre menor tamaño y mayor fidelidad.
- Diseñado para síntesis en local mediante el runtime Piper (ficheros ONNX + JSON de configuración).
- Spanish (es_ES: voces `carlfm` y `sharvard`; es_MX: voz `ald` en calidad `medium`), y catalán (`upc_ona`, `upc_pau`) y euskera (`antton`, `maider`), relevantes para despliegues en España.
- Integración en servicios web de TTS y aplicaciones asistidas por voz.
- No incluye capacidades de generación de texto, razonamiento, código, tool calling, agentes, visión ni audio más allá de la propia síntesis de voz.

## Casos de uso

- Asistentes de voz en local para domótica o dispositivos embebidos: las voces en ONNX de tamaño reducido (28-77 MB) permiten síntesis sin depender de la nube, útil en Raspberry Pi o dispositivos sin GPU.
- Atención al cliente con respuestas habladas en español: las voces `es_ES-carlfm`, `es_ES-sharvard` y `es_MX-ald` cubren castellano peninsular y mexicano para avisos, menús IVR o confirmaciones de pedido.
- Reproducibilidad en producción: al fijar revisiones del origen y hashes SHA-256, un equipo puede garantizar que las voces que sirve su servicio son exactamente las auditadas, sin cambios silenciosos.
- Aplicaciones de accesibilidad: lectura en voz alta de contenido web o documentos para usuarios con discapacidad visual, ejecutando la síntesis en el propio navegador o servidor.
- Automatización de contenidos audiovisuales: generación de locuciones para vídeos, podcasts o cursos e-learning en varios idiomas con una única infraestructura Piper.
- Investigación en TTS: punto de partida reproducible para comparar calidades (`x_low` frente a `medium`) y evaluar el comportamiento de Piper por idioma sin depender de la disponibilidad del repositorio origen.
- Cumplimiento y auditoría de licencias: el espejo clasifica las voces como "non-commercial" en TTSFree4U y permite excluir voces de uso comercial ambiguo antes de desplegar un servicio comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de los ficheros ONNX (28-77 MB por voz) la inferencia está pensada para ejecutarse en CPU.
- GPU recomendadas: no especificadas; el formato ONNX puede ejecutarse en CPU y, potencialmente, con aceleración ONNX Runtime en GPU, aunque no hay datos que lo confirmen.
- Cabe en dispositivos consumer y embebidos: sí, por el tamaño reducido de cada voz (típico de Piper), aunque la model card no detalla requisitos mínimos.
- Opciones de despliegue: runtime Piper (el proyecto al que pertenecen los ficheros `rhasspy/piper-voices`); llama.cpp, vLLM, Ollama o TGI no aplican a este tipo de modelo TTS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo / repositorio | Tipo | Tamaño | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `ttsfree/mirror-rhasspy-piper-voices` (este) | Espejo de voces Piper en ONNX | 6,0 GB total; 28-77 MB por voz | MIT (según card) | Hugging Face, espejo de TTSFree4U | Copia sin modificaciones, hashes verificados |
| `rhasspy/piper-voices` (origen) | Repositorio original de voces Piper | No disponible en la búsqueda | MIT (según card del espejo) | Hugging Face | Fuente original; el espejo preserva su disponibilidad |
| TTSFree / ttsfree.com (servicio) | Servicio TTS en línea | No aplica | No disponible | Web | Producto comercial/online, no un conjunto de pesos comparable |

No se dispone de datos de benchmarks ni de modelos comparables con los que contrastar rendimiento en la información proporcionada.

## Limitaciones y advertencias

- **No es un modelo original**: es un espejo sin modificaciones; los derechos y las posibles restricciones recaen en los autores originales de `rhasspy/piper-voices`. La licencia MIT declarada debe verificarse en el repositorio origen antes de un uso comercial.
- **Clasificación de derechos**: la propia model card indica que, en TTSFree4U, las voces se clasifican como "non-commercial" y que "non-commercial / unclear voices are removed before any commercial use of the site"; es decir, hay voces con estado de uso comercial poco claro.
- **Repositorio con 0 descargas y 0 likes**: el artefacto tiene muy poca trazabilidad pública de uso; conviene auditar los hashes antes de confiar en él.
- **Lista de ficheros incompleta en la información disponible**: la model card contiene más entradas de las aquí reflejadas; el inventario completo debe consultarse en el repositorio.
- **Sin datos de sesgos, alucinación o métricas de calidad**: no hay información sobre sesgos por voz/idioma ni evaluaciones objetivas (MOS, WER, etc.).
- **Restricciones de idioma**: la cobertura varía por idioma; algunas voces solo existen en calidad `medium` o `x_low` y no todas las variantes regionales están completas.
- **No apto para tareas de lenguaje**: es un sistema TTS; no debe usarse para generación de texto, razonamiento ni agentes.
- **Caveat de producción**: si el servicio dependiera del repositorio origen, este espejo mitiga el riesgo de desaparición, pero requiere monitorizar que las revisiones fijadas sigan siendo las deseadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ttsfree/mirror-rhasspy-piper-voices
- Repositorio origen: https://huggingface.co/rhasspy/piper-voices
- Servicio que consume el espejo: https://ttsfree4u.vercel.app
- Revisiones fijadas del origen: `6992629d6fdfcf57cbf19cae34e747a532a390f6` y `6f75de497640247e030d7607ac2a5fe335b6f8e9`
- Servicios TTSFree (referencias de la búsqueda web, no relacionadas directamente con el espejo): https://ttsfree.com/ , https://ttsfree.net/en , https://www.tts-free.com/ , https://ttsfree.in/

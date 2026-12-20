# wintas01/whisper-small-igbo-web

## Resumen

whisper-small-igbo-web es una conversión a ONNX del modelo theelvace/whisper-small-igbo, preparada por el usuario wintas01 para su uso en navegador mediante transformers.js. Se trata de un modelo de reconocimiento automático del habla (ASR) basado en la arquitectura Whisper small de OpenAI, afinado para el idioma igbo y redistribuido bajo licencia MIT.

El modelo está pensado para la aplicación Smart Secretary Assistant, donde la transcripción de audio de reuniones se ejecuta íntegramente en el dispositivo del usuario, sin enviar datos a servidores externos. El decodificador (y, según el nombre del archivo, el codificador en algunos casos) utiliza pesos cuantizados a 8 bits para reducir el tamaño y facilitar la inferencia en el navegador.

Su relevancia radica en que demuestra un flujo de despliegue de ASR multilingüe de bajo recurso (igbo) directamente en el cliente web, con implicaciones de privacidad y latencia, aunque la información pública disponible sobre el modelo es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | no disponible (variante small de Whisper, ~244M en el modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper small procesa ventanas de 30 segundos de audio) |
| Tipos de cuantizacion | pesos de 8 bits en decodificador (y codificador según archivo) |
| Idiomas soportados | igbo (según el modelo base); no se detallan otros |
| Licencia | MIT |
| Formato de pesos | ONNX (transformers.js) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper small de OpenAI, un transformer encoder-decoder diseñado para transcripción y traducción de voz. El modelo base theelvace/whisper-small-igbo fue afinado para igbo; esta versión aplica una conversión a ONNX y cuantización a 8 bits en el decodificador para su ejecución en navegador con transformers.js.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en el modelo base. Tampoco se documentan innovaciones técnicas adicionales más allá de la cuantización y el empaquetado ONNX para inferencia en cliente.

## Capacidades

- Reconocimiento automático del habla (ASR) en igbo.
- Transcripción de audio en el dispositivo del usuario (inferencia local en navegador).
- Ejecución mediante transformers.js con pesos ONNX cuantizados a 8 bits.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales.
- No se documenta soporte multilingüe más allá del igbo.

## Casos de uso

- Transcripción de reuniones en igbo en el navegador: la aplicación Smart Secretary Assistant procesa el audio localmente, evitando el envío de datos sensibles a servidores externos.
- Privacidad en entornos corporativos: al ejecutarse en el cliente, cumple requisitos de confidencialidad para grabaciones internas.
- Aplicaciones web sin backend de IA: integración directa con transformers.js en páginas estáticas o PWA.
- Accesibilidad para hablantes de igbo: subtitulado o transcripción en tiempo real de contenido hablado.
- Archivado y búsqueda de notas de voz: conversión de audio a texto almacenable y consultable localmente.
- Prototipado rápido de ASR de bajo recurso: base para experimentos con idiomas con pocos recursos sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño del repositorio: 0,2 GB, lo que sugiere un modelo manejable en memoria de navegador.
- VRAM estimada para inferencia: no disponible; al ser ONNX de 8 bits y ejecutarse en navegador, el consumo depende del runtime (WebGPU/WASM).
- GPU recomendadas: no disponible; la ejecución en navegador puede usar WebGPU o CPU vía WASM.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño reducido, aunque no hay datos oficiales.
- Opciones de despliegue: transformers.js (navegador), ONNX Runtime; no se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| whisper-small-igbo-web | no disponible (~244M base) | no disponible | MIT | Hugging Face (ONNX) |
| theelvace/whisper-small-igbo | no disponible (~244M base) | no disponible | MIT | Hugging Face |
| Whisper small (OpenAI) | ~244M | 30 s de audio | MIT | Hugging Face / OpenAI |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Información muy escasa: no hay datos de evaluación, idiomas adicionales ni métricas de calidad.
- Riesgo de alucinación en transcripciones, inherente a modelos Whisper, especialmente con audio ruidoso o fuera de dominio.
- Soporte limitado al igbo; no se garantiza funcionamiento en otros idiomas.
- La cuantización a 8 bits puede degradar la precisión respecto al modelo base en fp32/fp16.
- Licencia MIT permite uso comercial, pero se recomienda verificar las condiciones del modelo base theelvace/whisper-small-igbo.
- El modelo está orientado a navegador; el rendimiento depende del soporte WebGPU/WASM del cliente.

## Enlaces

- https://huggingface.co/wintas01/whisper-small-igbo-web
- https://huggingface.co/theelvace/whisper-small-igbo

# Pavijay74/indictrans2-ct2

## Resumen

`Pavijay74/indictrans2-ct2` es una conversión a formato CTranslate2 (cuantización int8) de los modelos destilados de 200M de parámetros de IndicTrans2, desarrollados por AI4Bharat. El repositorio agrupa dos carpetas: `en-indic/`, derivada de `ai4bharat/indictrans2-en-indic-dist-200M`, e `indic-en/`, derivada de `ai4bharat/indictrans2-indic-en-dist-200M`. El objetivo es ofrecer traducción automática offline entre inglés y lenguas de la India (tamil e hindi en el uso declarado por el autor) con un runtime ligero y eficiente.

La conversión no implica reentrenamiento ni ajuste fino: se leen los pesos originales en `safetensors`, se mapean a la arquitectura Transformer de CTranslate2 (pre-norm, posiciones sinusoidales, layer norm sobre embeddings y `</s>` como token de inicio del decodificador) y se cuantizan a int8. Los modelos SentencePiece y los vocabularios se copian sin cambios. El repositorio ocupa 0,4 GB y está pensado para integrarse en un asistente personal con soporte de inglés, tamil e hindi.

Su relevancia radica en que permite ejecutar traducción neuronal de calidad para lenguas indias en hardware modesto y sin conexión, algo útil en aplicaciones de privacidad, entornos sin red o despliegues en dispositivos con recursos limitados. El autor no publica métricas propias de rendimiento ni evaluaciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (pre-norm, posiciones sinusoidales, layer norm en embeddings), formato CTranslate2 |
| Parametros totales | 200M (modelos destilados de origen) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | Ingles (en), tamil (ta), hindi (hi) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (int8); modelos originales en safetensors |
| Tamano del repositorio | 0,4 GB |
| Modelo base | ai4bharat/indictrans2-en-indic-dist-200M y ai4bharat/indictrans2-indic-en-dist-200M |
| Pipeline | translation |

## Arquitectura y entrenamiento

El modelo subyacente es IndicTrans2 en su variante destilada de 200M de parámetros, una arquitectura Transformer encoder-decoder diseñada específicamente para traducción entre inglés y las 22 lenguas programadas de la India. La conversión a CTranslate2 mantiene la arquitectura original (pre-norm, embeddings posicionales sinusoidales, layer norm sobre los embeddings y uso de `</s>` como token de inicio del decodificador) y aplica cuantización int8 para reducir el tamaño y acelerar la inferencia en CPU o GPU.

No se ha realizado reentrenamiento ni ajuste fino durante la conversión. Los tokenizadores SentencePiece y los vocabularios se conservan sin modificar. El formato de entrada requiere etiquetas de idioma de origen y destino seguidas de las piezas SentencePiece, por ejemplo `eng_Latn tam_Taml ...`. Las lenguas indias se leen y escriben en caracteres devanagari; el tamil se convierte desde y hacia devanagari mediante un desplazamiento Unicode fijo, siguiendo el comportamiento de IndicTransToolkit de AI4Bharat. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo original dentro de la información proporcionada.

## Capacidades

- Traducción automática bidireccional entre inglés y lenguas indias (tamil e hindi en el uso declarado).
- Traducción offline sin dependencia de servicios en la nube, gracias al formato CTranslate2.
- Ejecución eficiente en CPU y GPU con cuantización int8.
- Soporte de etiquetas de idioma explícitas para seleccionar el par de traducción.
- Manejo de texto en devanagari para lenguas indias y conversión automática de tamil a/desde devanagari.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Traducción offline en asistentes personales: el modelo permite traducir conversaciones entre inglés y tamil o hindi sin conexión a internet, integrándose en aplicaciones de escritorio o móviles con CTranslate2 como runtime.
- Atención al cliente multilingüe en entornos con privacidad estricta: al ejecutarse localmente, evita enviar datos sensibles a servicios externos y cubre los pares inglés-tamil e inglés-hindi.
- Subtitulado y localización de contenido: se puede usar para traducir guiones o subtítulos entre inglés y lenguas indias en pipelines de postproducción, con la ventaja de un modelo de 200M parámetros que cabe en recursos modestos.
- Procesamiento de documentos en dispositivos con recursos limitados: la cuantización int8 y el tamaño de 0,4 GB permiten desplegar el modelo en equipos sin GPU dedicada para traducir correos, formularios o documentación interna.
- Integración en aplicaciones de mensajería: el modelo puede traducir mensajes entrantes y salientes en tiempo real entre inglés y tamil/hindi, con latencia baja al ejecutarse en CPU.
- Investigación en traducción de bajos recursos: sirve como punto de partida reproducible para experimentar con IndicTrans2 destilado en formato CTranslate2 y comparar con otras variantes o cuantizaciones.
- Despliegue en entornos sin red (kioscos, sistemas embebidos o instalaciones aisladas): al no requerir descargas en tiempo de ejecución, es adecuado para escenarios con conectividad restringida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 200M parámetros en int8 el modelo ocupa del orden de 0,2-0,4 GB en memoria, por lo que es viable en CPU y en GPU de gama baja.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente, y también funciona en CPU.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño del repositorio (0,4 GB).
- Opciones de despliegue: CTranslate2 (runtime nativo del formato), con integración en Python; no se documentan otros runtimes como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Pavijay74/indictrans2-ct2 | 200M (destilado) | No disponible | en, ta, hi | MIT | CTranslate2 int8 |
| ai4bharat/indictrans2-en-indic-dist-200M | 200M | No disponible | en y lenguas indias | MIT | safetensors |
| ai4bharat/indictrans2-indic-en-dist-200M | 200M | No disponible | lenguas indias y en | MIT | safetensors |

La diferencia principal frente a los modelos originales de AI4Bharat es el formato: CTranslate2 int8 frente a safetensors, lo que reduce el tamaño y facilita la inferencia offline, a costa de una posible pérdida mínima de precisión por la cuantización. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al tratarse de un modelo de traducción, puede heredar sesgos de los datos de entrenamiento originales de IndicTrans2.
- Riesgo de alucinación: no aplica en el mismo sentido que en modelos generativos abiertos, pero la traducción puede producir errores semánticos o terminológicos, especialmente en dominios especializados.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; el uso declarado cubre inglés, tamil e hindi, aunque el modelo base soporta más lenguas indias. El tamil requiere conversión a/desde devanagari mediante desplazamiento Unicode, lo que debe gestionarse en la aplicación.
- Restricciones de licencia: MIT, permisiva para uso comercial, con atribución a AI4Bharat según la licencia original.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia pública de uso extendido; la cuantización int8 puede degradar ligeramente la calidad frente al modelo original; no se proporcionan benchmarks ni pruebas de robustez.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Pavijay74/indictrans2-ct2
- Modelo base en-indic: https://huggingface.co/ai4bharat/indictrans2-en-indic-dist-200M
- Modelo base indic-en: https://huggingface.co/ai4bharat/indictrans2-indic-en-dist-200M
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- Paper IndicTrans2 (Gala et al., TMLR 2023): no se proporciona URL en la información disponible.

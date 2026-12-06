# TTSBard/kyutai-en-clone-onnx

## Resumen

Kyutai English ONNX with WAV voice reference es un paquete de inferencia para síntesis de voz (text-to-speech) en inglés derivado del modelo `kyutai/pocket-tts` de Kyutai. Lo publica TTSBard, un proyecto de utilidades TTS de código abierto, como espejo no oficial con el objetivo de permitir la distribución local y el empaquetado offline de su aplicación de escritorio. No se trata de un modelo entrenado por TTSBard, sino de una conversión del checkpoint original de Kyutai a formato ONNX con cuantización INT8 de dos de sus componentes (FlowLM y el decodificador Mimi).

El paquete contiene cinco grafos ONNX exportados con herramientas adaptadas de PocketTTS.cpp, además del checkpoint y el tokenizador originales incluidos byte a byte. El modelo sintetiza voz en inglés a 24 kHz a partir de una referencia de voz en formato WAV que el usuario debe proporcionar; no incluye presets de voz. Con 109.502.146 parámetros y un repositorio de 0,4 GB, está pensado para ejecutarse en CPU mediante onnxruntime.

Su relevancia es práctica: elimina la fricción de acceso a repositorios con permisos restringidos y tokens de Hugging Face para usuarios de la aplicación TTSBard, y ofrece una ruta de despliegue ONNX ligera para clonación de voz en local. La licencia es CC BY 4.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pocket TTS de Kyutai (FlowLM + decodificador Mimi), exportada a grafos ONNX |
| Parametros totales | 109.502.146 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 en FlowLM y en el decodificador Mimi; checkpoint original sin cuantizar incluido |
| Idiomas soportados | en (inglés) |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (5 grafos) y safetensors (checkpoint original) |

## Arquitectura y entrenamiento

El paquete deriva del checkpoint inglés de `kyutai/pocket-tts` en la revisión `db04f0e`, que Kyutai entrena y publica. La arquitectura subyacente combina FlowLM, un modelo de lenguaje de flujo para la generación de tokens acústicos, con el decodificador neuronal Mimi para convertir dichos tokens en audio a 24 kHz. TTSBard no reentrena ni ajusta el modelo: exporta cinco grafos ONNX con herramientas adaptadas de PocketTTS.cpp, cuantiza FlowLM y Mimi a INT8 y añade rutas locales y el descriptor del paquete.

El condicionamiento de voz se realiza mediante un tensor de referencia extraído del propio checkpoint, de modo que el paquete no incorpora voces predefinidas: el usuario debe aportar un WAV de referencia cuya utilización tenga autorizada. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo original.

## Capacidades

- Síntesis de voz en inglés a 24 kHz a partir de texto.
- Clonación de voz zero-shot mediante referencia WAV proporcionada por el usuario.
- Ejecución local en CPU mediante onnxruntime, sin dependencia de GPU.
- Empaquetado offline: no requiere tokens de acceso ni permisos especiales en Hugging Face.
- Integración con la aplicación de escritorio TTSBard mediante el descriptor de paquete incluido.
- No soporta otros idiomas distintos del inglés.
- No incluye tool calling, agentes, visión ni audio de entrada.
- No dispone de presets de voz; toda voz debe provenir de una referencia externa.

## Casos de uso

- Lectura por voz de documentos y artículos en aplicaciones de escritorio: el paquete se carga en TTSBard y sintetiza texto en inglés a 24 kHz en CPU, sin necesidad de conexión ni de credenciales.
- Clonación de voz para audiolibros y contenido narrado: el usuario aporta un WAV de referencia con una voz autorizada y el modelo genera el resto de la narración con ese timbre.
- Asistentes locales sin conexión: al ejecutarse sobre onnxruntime en CPU, puede integrarse en entornos aislados o con requisitos de privacidad donde no se permite enviar texto a servicios en la nube.
- Pruebas de accesibilidad y prototipado de interfaces habladas: permite validar flujos de lectura de pantalla o respuestas habladas con un coste de infraestructura mínimo.
- Generación de avisos y mensajes pregrabados en inglés: útil para producir variantes de un mismo mensaje con distintas voces de referencia sin recurrir a estudios de grabación.
- Investigación en conversión texto-a-voz: el formato ONNX y la cuantización INT8 permiten medir el impacto de la cuantización en calidad y latencia sobre el checkpoint original de Kyutai.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU mediante onnxruntime; el paquete está diseñado explícitamente para ejecución local en CPU.
- VRAM estimada: no aplica en el modo previsto (CPU); con 109,5 M de parámetros, la huella en memoria es reducida y el repositorio completo ocupa 0,4 GB.
- GPU recomendadas: no disponibles; no se documenta aceleración por GPU para este paquete.
- Cabe en cualquier equipo de consumo capaz de ejecutar onnxruntime; no requiere GPU dedicada.
- Opciones de despliegue: onnxruntime (librería declarada) y la aplicación TTSBard; para instalar manualmente, los nueve archivos del modelo deben colocarse juntos en un directorio llamado `kyutai-en-clone` bajo `models/pocket` en el directorio de datos del programa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| TTSBard/kyutai-en-clone-onnx | 109,5 M | en | ONNX + safetensors | CC BY 4.0 | Espejo no oficial de pocket-tts, cuantizado INT8, ejecución en CPU |
| kyutai/pocket-tts | no disponible | no disponible | no disponible | no disponible | Modelo original de Kyutai; este paquete deriva del checkpoint inglés |
| Alternativas TTS open source de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

## Limitaciones y advertencias

- Es un espejo no oficial: todo el crédito y copyright corresponden a Kyutai; el autor declara que retirará el repositorio si se solicita.
- Solo soporta inglés; no se debe esperar calidad en otros idiomas.
- No incluye presets de voz: la calidad y el timbre dependen por completo del WAV de referencia aportado, y el usuario debe disponer de permiso para usar esa voz.
- La cuantización INT8 de FlowLM y del decodificador Mimi puede degradar la calidad del audio respecto al checkpoint original; no se documentan métricas de dicha degradación.
- Riesgo de alucinación acústica y de artefactos en la síntesis, habitual en modelos TTS; no se han publicado evaluaciones al respecto.
- La licencia CC BY 4.0 exige atribución; deben respetarse además los términos del modelo original de Kyutai.
- La clonación de voz plantea riesgos de suplantación y uso indebido; es responsabilidad del integrador aplicar controles y consentimiento.
- El paquete está pensado para la aplicación TTSBard; su uso fuera de ella requiere replicar la disposición de archivos y el descriptor documentados.
- No se dispone de información sobre sesgos del modelo original ni sobre su comportamiento en textos largos o dominios especializados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TTSBard/kyutai-en-clone-onnx
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Checkpoint inglés de origen (revisión db04f0e): https://huggingface.co/kyutai/pocket-tts/tree/db04f0e653473e5c7333c69686ac92b7460b0c1d/languages/english
- Aplicación TTSBard: https://github.com/ttsbard/TTSBard
- Herramientas de exportación PocketTTS.cpp: https://github.com/VolgaGerm/PocketTTS.cpp
- Kyutai: https://kyutai.org/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/

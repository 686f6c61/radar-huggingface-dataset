# silicondali/doodle-magic-translation

## Resumen

Doodle Magic Translation es una colección de paquetes de traducción on-device publicada por el desarrollador silicondali para su aplicación Doodle Magic AI. No se trata de un modelo único entrenado desde cero, sino de un agregado de modelos de traducción automática neuronal preexistentes empaquetados para su ejecución local en dispositivos móviles. El objetivo es traducir al inglés las indicaciones de dibujo que los usuarios escriben en su idioma nativo, sin enviar datos a ningún servidor.

La mayor parte de los paquetes provienen de los modelos student de Firefox Translations de Mozilla, basados en la arquitectura Marian y distribuidos en formato int8 con vocabulario SentencePiece y lista corta léxica. Cubren trece pares de idiomas hacia el inglés (árabe, alemán, español, francés, hindi, italiano, japonés, coreano, portugués, ruso, turco y chino simplificado). El par griego-inglés se cubre con el modelo Opus-MT de Helsinki-NLP, convertido a formatos móviles (TFLite para Android y CoreML para iOS) sin reentrenamiento.

El interés de esta ficha es limitado para quien busque un modelo de propósito general: se trata de un artefacto de despliegue orientado a una app concreta, con 17 descargas y sin métricas de calidad publicadas. Resulta relevante como ejemplo de empaquetado de traducción neuronal de baja latencia en dispositivo y de gestión de licencias heterogéneas (MPL-2.0 y CC-BY-4.0) en un mismo repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo Marian (modelos student de Firefox Translations y Opus-MT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens de origen y destino en TFLite; 128 tokens de entrada en CoreML |
| Tipos de cuantizacion | int8 (pesos); cómputo fp16 en CoreML |
| Idiomas soportados | ar, de, es, fr, hi, it, ja, ko, pt, ru, tr, zh, el, en (todos hacia el inglés) |
| Licencia | MPL-2.0 (paquetes Bergamot) y CC-BY-4.0 (paquete Marian griego) |
| Formato de pesos | intgemm.alphas (Bergamot), TFLite (LiteRT) y CoreML ML Programs (Marian) |

## Arquitectura y entrenamiento

Los paquetes de la carpeta `bergamot/` son copias sin modificar de los modelos student de Firefox Translations de Mozilla, decompressed desde el registro público de Mozilla y verificados mediante SHA-256 contra el `uncompressedHash` del registro. Internamente son transformadores encoder-decoder Marian destilados (student) con cuantización int8 en formato `intgemm.alphas`, vocabulario SentencePiece y lista corta léxica. La mayoría usa la variante `base-memory`; hindi y turco usan la variante `tiny`; japonés, coreano y chino usan variantes `cjk_retrain_base-memory`. No se aporta información sobre el número de parámetros ni sobre los datos de entrenamiento originales.

El paquete `marian/el-en` corresponde a `opus-mt-tc-big-el-en` de Helsinki-NLP, sin reentrenamiento. El autor solo realizó conversiones de formato: exportación a LiteRT con caché clave/valor de forma fija (hasta 64 tokens en origen y destino) y cuantización int8 de pesos para Android; y exportación a CoreML ML Programs con pesos int8 y cómputo fp16 (entradas de hasta 128 tokens, máscaras de atención con −1e4) para iOS. El vocabulario `source.spm` y el `vocab.json` son copias sin modificar del repositorio original. El runtime es bergamot-translator (MPL-2.0) y marian (MIT), integrados en la app.

## Capacidades

- Traducción automática de texto de trece idiomas hacia el inglés, en un único sentido por paquete.
- Ejecución completamente local en el dispositivo, sin llamadas a servidor.
- Modelos optimizados para latencia baja en móvil: cuantización int8 y caché clave/valor de forma fija.
- Integración con SentencePiece para tokenización y con lista corta léxica para acelerar la decodificación en los paquetes Bergamot.
- Soporte de dos plataformas móviles mediante formatos distintos: TFLite para Android y CoreML para iOS.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento.

## Casos de uso

- Traducción de indicaciones de dibujo en la app Doodle Magic AI: el usuario escribe una indicación en su idioma y el paquete correspondiente la convierte al inglés antes de pasarla al generador de imágenes, todo en el teléfono.
- Aplicaciones de dibujo o creatividad offline: cualquier app que necesite aceptar indicaciones en varios idiomas sin conexión puede reutilizar los paquetes Bergamot con el runtime bergamot-translator.
- Procesamiento de texto en entornos con requisitos de privacidad: al no salir los datos del dispositivo, encaja en escenarios donde no se permite enviar contenido del usuario a servicios externos.
- Traducción de formularios o campos cortos en apps móviles: la ventana de 64 tokens (TFLite) o 128 (CoreML) es suficiente para frases y etiquetas breves.
- Prototipado de pipelines de traducción multilingüe en Android con LiteRT: los ficheros TFLite pueden cargarse directamente con el intérprete de LiteRT para pruebas de latencia.
- Integración en apps iOS mediante CoreML: los `encoder.mlmodelc` y `decoder.mlmodelc` compilados con `xcrun coremlcompiler` se pueden enlazar en un proyecto Xcode para traducción local.
- Evaluación comparativa de modelos student de Mozilla frente a Opus-MT en un mismo dispositivo: el repositorio reúne ambos enfoques y permite medir diferencias de calidad y velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; son modelos para CPU móvil. El repositorio ocupa 1,0 GB en total, pero cada paquete individual es mucho menor (los modelos student Bergamot suelen pesar decenas de MB en int8; el dato exacto por paquete no está disponible).
- GPU recomendadas: no requiere GPU dedicada; está pensado para CPU de teléfono. En escritorio podría ejecutarse en CPU sin aceleración.
- ¿Cabe en GPU de consumo? Sí, con enorme holgura, aunque no es su objetivo; cualquier GPU moderna puede ejecutarlos, pero el runtime bergamot-translator está optimizado para CPU.
- Opciones de despliegue: bergamot-translator (MPL-2.0) y marian (MIT) para los paquetes Bergamot; intérprete LiteRT para los `.tflite`; CoreML en iOS para los `.mlmodelc`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Doodle Magic Translation (este) | no disponible | 64-128 tokens | 13 → en | MPL-2.0 + CC-BY-4.0 | intgemm, TFLite, CoreML |
| Firefox Translations (Mozilla), original | no disponible | no disponible | múltiples pares | MPL-2.0 | binario Bergamot |
| Helsinki-NLP Opus-MT el-en | no disponible | no disponible | el → en | CC-BY-4.0 | safetensors, PyTorch |
| NLLB-200 distilled 600M | 600 M | 512 tokens | 200 idiomas | CC-BY-NC-4.0 | safetensors, PyTorch |

La comparación es aproximada: este repositorio no es un modelo nuevo sino un empaquetado de los dos primeros. Frente a NLLB, la cobertura de idiomas es mucho menor y la licencia es más permisiva para uso comercial, pero no hay datos de calidad comparables.

## Limitaciones y advertencias

- Traducción unidireccional: todos los paquetes traducen hacia el inglés; no hay pares inversos ni entre idiomas distintos del inglés.
- Ventana muy corta: 64 tokens en TFLite y 128 en CoreML, insuficiente para párrafos largos o documentos.
- Sin métricas de calidad publicadas: no hay BLEU, COMET ni evaluaciones humanas en la información disponible; la calidad es la de los modelos student originales, típicamente inferior a modelos grandes.
- Riesgo de alucinación y de traducciones erróneas en frases ambiguas, jerga o texto fuera de dominio; los modelos student de Mozilla están optimizados para frases cortas y web general.
- Sesgos: no se documentan sesgos específicos, pero al ser modelos derivados de corpus web pueden reflejar sesgos de esos datos.
- Licencias heterogéneas: los paquetes Bergamot están bajo MPL-2.0 (requiere publicar modificaciones de los ficheros cubiertos) y el paquete griego bajo CC-BY-4.0 (requiere atribución a Helsinki-NLP). El uso comercial es posible, pero hay que cumplir ambas condiciones según el paquete.
- El runtime bergamot-translator y marian tienen sus propias licencias (MPL-2.0 y MIT) que deben respetarse al redistribuir.
- El repositorio tiene muy poca tracción (17 descargas, 0 likes) y no hay garantía de mantenimiento.
- No es un modelo de propósito general: no genera texto libre, no razona, no hace código ni matemáticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/silicondali/doodle-magic-translation
- Repositorio de Firefox Translations de Mozilla: https://github.com/mozilla/translations
- Registro de modelos de Mozilla (índice): https://storage.googleapis.com/moz-fx-translations-data--303e-prod-translations-data/db/models.json
- Modelo Opus-MT griego-inglés: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-el-en
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Cita de Opus-MT: Tiedemann, J. y Thottingal, S. (2020). OPUS-MT — Building open translation services for the World. EAMT 2020.

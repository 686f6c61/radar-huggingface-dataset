# origin-five-labs/accent-coach-kokoro

## Resumen

Accent-coach-kokoro es una reexportación del modelo de síntesis de voz Kokoro-82M (hexgrad), empaquetada para su ejecución en dispositivos Apple mediante Core ML y el runtime ExecuTorch. Lo publica el usuario origin-five-labs y su valor diferencial no está en los pesos (idénticos al modelo base, licencia Apache 2.0) sino en un parche del grafo exportado que corrige un defecto de las capas recurrentes bidireccionales cuando procesan el relleno de la dimensión de tokens.

El problema concreto que resuelve es acústico: en la exportación estándar, las LSTM bidireccionales recorren también el padding que rellena el eje de tokens hasta 128 posiciones, de modo que el paso hacia atrás alcanza el último token real en un estado contaminado por el relleno. El resultado son duraciones demasiado cortas en los sonidos finales y un chasquido al terminar cada locución. El parche hace que cada pasada hacia atrás arranque desde el último token real del texto.

El modelo es relevante para quien integre síntesis de voz en aplicaciones React Native o iOS con el paquete software-mansion/react-native-executorch-kokoro: este artefacto es intercambiable por los ficheros de `coreml/standard/*` sin tocar voces ni fonemizador. Con 82 millones de parámetros y un repositorio de 0,4 GB, está pensado para inferencia local en dispositivo, no para servidores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de síntesis de voz (Kokoro-82M) con capas LSTM bidireccionales, exportada a Core ML mediante ExecuTorch |
| Parametros totales | 82 M (heredados de hexgrad/Kokoro-82M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; eje de tokens fijado a 128 posiciones en la exportación |
| Tipos de cuantizacion | no disponible (la receta usa `--size standard`, sin detallar precisión) |
| Idiomas soportados | no disponible en la model card; depende de las voces y el fonemizador del paquete original, que no se incluyen |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (paquete .mlpackage/.mlmodelc generado por ExecuTorch); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Kokoro-82M es un sistema TTS de 82 millones de parámetros con una etapa de fonemización previa y una red acústica que incluye LSTM bidireccionales para modelar el contexto temporal de la secuencia de fonemas. Esta publicación no reentrena ni modifica los pesos: aplica la receta de exportación de software-mansion-labs/executorch-export-recipes (`exporter_models/kokoro`, backend `coreml`, tamaño `standard`) junto con un parche adicional, `v1/export-recipe.patch`.

La innovación técnica es exclusivamente de exportación: el parche altera el recorrido de las pasadas hacia atrás de las LSTM para que comiencen en el último token real del texto en lugar de en la posición 128 que ocupa el relleno. Esto elimina el estado contaminado por padding y restaura duraciones correctas en los sonidos finales. No hay datos publicados sobre tokens de entrenamiento, composición del dataset ni etapas de RLHF o DPO en la información disponible.

## Capacidades

- Síntesis de voz a partir de texto (pipeline text-to-speech), con salida de audio generada localmente en el dispositivo.
- Ejecución en Core ML a través de ExecuTorch, orientada a Apple Silicon y dispositivos iOS.
- Corrección de la prosodia final de las locuciones gracias al parche de las capas recurrentes (duraciones correctas y ausencia del chasquido de cierre).
- Intercambiabilidad directa con los ficheros `coreml/standard/*` de software-mansion/react-native-executorch-kokoro.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento; es un modelo puramente TTS.
- El soporte multilingüe no está especificado en la model card y queda supeditado a las voces y el fonemizador externos.

## Casos de uso

- Aplicaciones React Native de aprendizaje de idiomas: sustituir los ficheros `coreml/standard/*` del paquete react-native-executorch-kokoro por este artefacto para obtener locuciones con finales bien pronunciados, algo crítico cuando el alumno debe imitar la última sílaba.
- Lectura por voz en apps iOS sin conexión: al ejecutarse sobre Core ML en el dispositivo, permite narrar contenido sin enviar texto a servidores externos.
- Accesibilidad: convertir texto de interfaces, notificaciones o documentos en audio para usuarios con discapacidad visual, con latencia local y sin coste por petición.
- Prototipado de asistentes conversacionales en movilidad: integrar el modelo en un pipeline de voz a texto más LLM más TTS, donde la etapa de síntesis corre en el terminal.
- Evaluación de calidad de exportaciones: usar este repositorio como referencia para comparar el comportamiento de las LSTM con y sin el parche de padding en pruebas acústicas automatizadas.
- Demos y pruebas de concepto de TTS en dispositivo: el tamaño de 0,4 GB y los 82 M de parámetros permiten incluirlo en builds de desarrollo sin infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en dispositivo Apple (Core ML); no está pensado para GPU de servidor ni para CUDA.
- VRAM estimada: no disponible; al ser un modelo de 82 M de parámetros y ejecutarse en Core ML, el consumo se mide en memoria unificada del dispositivo, no en VRAM dedicada.
- GPU recomendadas: no aplica; el backend objetivo es Core ML sobre Apple Silicon (Neural Engine y GPU integrada).
- Cabe en hardware de consumo Apple por diseño; no se especifican modelos concretos de iPhone, iPad o Mac.
- Opciones de despliegue: runtime ExecuTorch con backend Core ML, integrado en software-mansion/react-native-executorch-kokoro. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / eje de tokens | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| origin-five-labs/accent-coach-kokoro | 82 M | 128 posiciones (exportación) | Apache 2.0 | Hugging Face, 0 descargas | Reexportación Core ML con parche de LSTM |
| hexgrad/Kokoro-82M | 82 M | no disponible | Apache 2.0 | Hugging Face (modelo base) | Pesos originales; requiere exportación propia |
| Exportación estándar de executorch-export-recipes | 82 M | 128 posiciones | Apache 2.0 (hereda) | GitHub | Mismo grafo sin el parche; finales truncados y chasquido |

## Limitaciones y advertencias

- No incluye voces ni ficheros del fonemizador: hay que aportarlos desde el paquete original, por lo que el modelo no es autónomo tal cual.
- Solo cubre el backend Core ML en tamaño `standard`; no hay variantes para otras plataformas ni cuantizaciones documentadas.
- El repositorio tiene 0 descargas y 1 like, sin validación comunitaria publicada; conviene verificar la calidad acústica antes de usarlo en producción.
- Los idiomas soportados no están declarados; la cobertura lingüística dependerá enteramente de las voces y el fonemizador que se adjunten.
- Riesgo de alucinación acústica y errores de pronunciación inherentes al modelo base, especialmente en textos con símbolos, cifras o nombres propios.
- Aunque la licencia es Apache 2.0, el uso comercial debe respetar también las condiciones de las voces y el fonemizador de terceros que se integren.
- Al ser un artefacto de exportación, cualquier cambio en el runtime ExecuTorch o en Core ML puede requerir reexportar con la receta y el parche.

## Enlaces

- Hugging Face: https://huggingface.co/origin-five-labs/accent-coach-kokoro
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Recetas de exportación: https://github.com/software-mansion-labs/executorch-export-recipes
- Paquete React Native: software-mansion/react-native-executorch-kokoro (referenciado en la model card, sin URL directa en la información disponible)

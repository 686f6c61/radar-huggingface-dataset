# tesseract-rat/tesseract_100M_prerelease

## Resumen

Tesseract 100M prerelease es un modelo de lenguaje experimental de 104,7 millones de parametros desarrollado por el usuario tesseract-rat, concebido como modelo de chat para la aplicacion Android Tesseract. Emplea una arquitectura propia denominada `tesseract`, de tipo recurrente con estado (recurrent state model), que no es compatible con llama.cpp estandar y requiere un fork especifico del motor. El modelo se distribuye en formato GGUF cuantizado y esta pensado para ejecucion en dispositivo (on-device) sobre CPU en Android arm64-v8a.

Se trata de una preview de investigacion claramente inacabada: el autor la describe como un checkpoint SFT-150 insuficientemente entrenado (underfit) que divaga, alucina, entra en bucles y filtra tokens especiales, sin filtro de seguridad. Su relevancia no reside en la calidad conversacional, sino en servir como prueba de concepto de la arquitectura Tessa y del pipeline de la aplicacion: el propio autor remite a un checkpoint posterior (`RAT_100M_tessa-sft-v2_111k_600_prerelease`) con mejor perdida de validacion (4,475 frente a 4,984).

El contexto es de 2048 tokens, con un entrenamiento base a 2k y una cola corta de 4k, y el unico idioma declarado es ingles. La licencia es `tessa-research-preview`, con terminos de redistribucion aun no definitivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `tesseract` (modelo recurrente con estado; requiere fork de llama.cpp) |
| Parametros totales | 104.732.928 (aproximadamente 100M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (entrenamiento base a 2k con cola corta de 4k) |
| Tipos de cuantizacion | Q4_0 y Q8_0 (GGUF); el checkpoint posterior incluye tambien F16 |
| Idiomas soportados | en (ingles) |
| Licencia | tessa-research-preview (campo `license: other`) |
| Formato de pesos | GGUF (embebe la plantilla ChatML) |

## Arquitectura y entrenamiento

La arquitectura `tesseract` es un modelo recurrente con estado, no un transformer clasico, y por ello exige el fork `ml-lab/llama.cpp` en lugar de llama.cpp estandar, Ollama o LM Studio. La plantilla de chat es un ChatML orientado a objetos, donde `other` corresponde al usuario y `self` a Tessa. El runtime previsto es CPU mediante llama.cpp, con compilacion para Android arm64-v8a (y x86_64 compilable).

No se dispone de datos sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO. La model card indica que este checkpoint corresponde a una criba SFT de 150 pasos, insuficiente (underfit), y que el checkpoint posterior parte de una base de 111k pasos mas 1k pasos de SFT, con una perdida de entropia cruzada de validacion de 4,475 frente a 4,984 en esta version. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, en modo chat multi-turno mediante la plantilla ChatML propia.
- Ejecucion en dispositivo (on-device) sobre CPU en Android arm64-v8a, orientada a moviles.
- Carga y verificacion por parte de la aplicacion Tesseract, que comprueba `general.architecture == tesseract`, tamano y SHA256 antes de cargar el modelo.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue: limitada al ingles segun los metadatos.
- Advertencia: al ser un checkpoint underfit, la generacion presenta divagacion, bucles, alucinaciones y fugas de tokens especiales.

## Casos de uso

- Pruebas de integracion del pipeline de la aplicacion Tesseract: sirve para validar la descarga, la verificacion de manifiesto (arquitectura, tamano y SHA256) y la carga del modelo en Android antes de pasar a checkpoints superiores.
- Validacion del fork de llama.cpp: permite comprobar que la arquitectura `tesseract` compila y ejecuta correctamente en arm64-v8a y x86_64 con `llama-cli`.
- Experimentacion con arquitecturas recurrentes de estado: util como banco de pruebas para investigar modelos recurrentes pequenos frente a transformers de tamano equivalente.
- Evaluacion de cuantizacion en dispositivo: comparar Q4_0 (78,7 MB, opcion por defecto en telefono) y Q8_0 (115,9 MB, opcion de calidad) en terminos de velocidad y coherencia en CPU movil.
- Demostracion de chat local sin conexion: escenario de prototipo para conversacion basica en ingles en un telefono, siempre que se asuma la baja calidad del checkpoint.
- Referencia de linea base para el checkpoint posterior: permite medir la mejora en perdida de validacion y coherencia al pasar de SFT-150 a la version `sft-v2_111k_600`.
- Estudio de fallos de modelos pequenos: analisis de fugas de tokens especiales, repeticiones y alucinaciones en modelos de 100M parametros como caso de estudio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato numerico de evaluacion es la perdida de entropia cruzada de validacion: 4,984 en este checkpoint (SFT-150) frente a 4,475 en el checkpoint posterior `RAT_100M_tessa-sft-v2_111k_600_prerelease`.

## Requisitos de hardware

- VRAM/RAM para inferencia: el modelo corre en CPU; Q4_0 ocupa 78.744.160 bytes (aproximadamente 75 MB) y Q8_0 ocupa 115.903.072 bytes (aproximadamente 110 MB).
- GPU recomendadas: no aplica; el runtime previsto es CPU mediante llama.cpp. No se documenta soporte de aceleracion GPU.
- Compatibilidad con GPU de consumo: no relevante para el caso de uso previsto (on-device en Android).
- Opciones de despliegue: exclusivamente el fork `ml-lab/llama.cpp` (comando `llama-cli -m preview/tessa-sft150-q4_0.gguf -p "Hello" -n 128`) o la aplicacion Tesseract para Android. llama.cpp estandar, Ollama, LM Studio y TGI no cargan este modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparativos en la informacion proporcionada. A continuacion se comparan caracteristicas estructurales con alternativas de tamano similar (los datos de los modelos alternativos son de conocimiento general y no provienen de la informacion de la busqueda):

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Notas |
|---|---|---|---|---|---|
| Tesseract 100M prerelease | 104,7M | 2048 | Recurrente con estado (`tesseract`) | tessa-research-preview | Requiere fork de llama.cpp; preview underfit |
| Llama 3.2 1B | 1,2B | 128k | Transformer | Llama 3.2 Community | Requiere llama.cpp estandar; mucho mayor |
| Qwen2.5 0.5B | 0,49B | 32k | Transformer | Apache 2.0 | Compatible con llama.cpp estandar |
| SmolLM2 135M | 135M | 8192 | Transformer | Apache 2.0 | Tamano comparable; compatible con llama.cpp estandar |

## Limitaciones y advertencias

- Checkpoint underfit (SFT-150): se espera texto incoherente o repetitivo, divagacion y bucles.
- Fugas de tokens especiales y alucinaciones frecuentes; no debe usarse como oraculo ni como asistente fiable.
- Sin filtro de seguridad en la build M1; no apto para produccion ni para atencion al usuario final.
- Contexto limitado a 2048 tokens y entrenamiento base a 2k con cola corta de 4k.
- Solo ingles; no hay soporte multilingue declarado.
- Licencia `tessa-research-preview` con terminos de redistribucion no definitivos: el autor pide contactar antes de replicar el modelo o usarlo comercialmente.
- Incompatibilidad con llama.cpp estandar, Ollama y LM Studio; depende de un fork concreto del motor, lo que anade riesgo de mantenimiento.
- Sesgos conocidos: no documentados, pero al ser un modelo de 100M entrenado en un dataset no descrito, el riesgo de sesgos y de conocimiento muy limitado es alto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tesseract-rat/tesseract_100M_prerelease
- Checkpoint posterior: https://huggingface.co/tesseract-rat/RAT_100M_tessa-sft-v2_111k_600_prerelease
- Coleccion de previews: https://huggingface.co/collections/tesseract-rat/preview
- Aplicacion Tesseract para Android: https://git.pvlb.dev/android/tesseract
- Fork del motor llama.cpp: https://git.pvlb.dev/ml-lab/llama.cpp

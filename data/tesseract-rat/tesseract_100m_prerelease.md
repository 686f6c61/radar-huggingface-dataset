# tesseract-rat/tesseract_100M_prerelease

## Resumen

Tesseract 100M prerelease es un modelo de lenguaje conversacional experimental desarrollado por el usuario tesseract-rat para la aplicacion Android Tesseract. Se presenta explicitamente como una prueba de infraestructura (pipeline test) y no como un asistente util: la model card advierte que la etapa de ajuste supervisado (SFT-150) esta infraentrenada y producira texto incoherente o repetitivo. Con 104.732.928 parametros totales, esta disenado para ejecutarse en CPU en dispositivos Android mediante una bifurcacion especifica de llama.cpp.

El modelo emplea una arquitectura propietaria denominada "tesseract", descrita como un modelo de estado recurrente (recurrent state model), y no un transformer convencional. Requiere una bifurcacion de llama.cpp mantenida en git.pvlb.dev/ml-lab para poder cargarse, lo que limita su uso a entornos que acepten esa dependencia. Su ventana de contexto es de 2048 tokens, entrenada a 2k con una cola corta de 4k.

Su relevancia es limitada y de caracter exploratorio: sirve como banco de pruebas para el motor de inferencia en Android y para validar el manifiesto de modelos de la app (verificacion de arquitectura, tamano y SHA256), no como modelo de produccion. La licencia es una vista previa de investigacion (tessa-research-preview) con terminos de redistribucion no definitivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | tesseract (modelo de estado recurrente; requiere fork de llama.cpp) |
| Parametros totales | 104.732.928 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (entrenado a 2k con cola corta de 4k) |
| Tipos de cuantizacion | Q4_0 y Q8_0 (GGUF publicados) |
| Idiomas soportados | en (ingles) |
| Licencia | tessa-research-preview (terminos no definitivos) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura "tesseract" se describe como un modelo de estado recurrente, lo que lo aleja del transformer estandar y lo acerca a familias como los modelos recurrentes con estado comprimido. No se dispone de detalles sobre el numero de capas, dimensiones ocultas, mecanismo de atencion o composicion del dataset de entrenamiento. El contexto de 2048 tokens sugiere un diseno orientado a conversacion corta en dispositivo.

El ajuste se realizo mediante SFT (etapa denominada SFT-150), que la propia model card califica de infraentrenada (underfit). No se menciona RLHF, DPO ni datos de preferencia. La plantilla de chat es un ChatML orientado a objetos, donde el rol `other` corresponde al usuario y `self` a Tessa. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, con calidad limitada por el SFT infraentrenado.
- Soporte de plantilla de chat ChatML orientada a objetos (roles `other` y `self`).
- Ejecucion en CPU sobre Android arm64-v8a mediante llama.cpp (compilable tambien para x86_64).
- Integracion con el manifiesto de modelos de la app Tesseract (verificacion de arquitectura, tamano y SHA256).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue: solo ingles.

## Casos de uso

- Prueba de pipeline de inferencia en Android: validar que el fork de llama.cpp carga correctamente un GGUF con arquitectura `tesseract` en un dispositivo arm64-v8a, verificando el manifiesto y el SHA256 antes de la carga.
- Banco de pruebas para desarrollo de la app Tesseract: comprobar el flujo Settings → Models → descarga/importacion y la seleccion de modelo en la interfaz.
- Evaluacion comparativa de cuantizaciones en movil: medir el equilibrio calidad/espacio entre Q4_0 (78,7 MB, opcion por defecto en telefono) y Q8_0 (115,9 MB, opcion de calidad) sobre el mismo dispositivo.
- Validacion de la plantilla ChatML orientada a objetos: verificar que el formateo de turnos `other`/`self` se aplica correctamente en el runtime.
- Investigacion sobre modelos de estado recurrente de bajo parametraje: usar el modelo como referencia para estudiar el comportamiento de arquitecturas no transformer en contextos de 2k tokens.
- Pruebas de integracion continua del fork de llama.cpp: ejecutar `llama-cli` con el GGUF para detectar regresiones en el soporte de la arquitectura `tesseract`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso principal, ya que el runtime objetivo es CPU; el modelo pesa 78,7 MB en Q4_0 y 115,9 MB en Q8_0, por lo que la memoria necesaria es minima (del orden de cientos de MB incluyendo el runtime).
- GPU recomendadas: no se documentan; el diseno apunta a CPU en Android arm64-v8a.
- Compatibilidad con GPU de consumo: irrelevante para el caso de uso; el modelo cabe en cualquier dispositivo movil moderno por tamano.
- Opciones de despliegue: llama.cpp mediante el fork en git.pvlb.dev/ml-lab/llama.cpp; la app Android Tesseract como cliente. No se mencionan vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Tesseract 100M prerelease | 104,7 M | 2048 | tessa-research-preview | GGUF en HF | Requiere fork de llama.cpp; SFT infraentrenado |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos de la misma categoria en la informacion proporcionada |

No se dispone de informacion sobre modelos comparables de estado recurrente o de ~100M parametros orientados a Android en la documentacion facilitada.

## Limitaciones y advertencias

- SFT infraentrenado: se esperan fugas de tokens especiales y texto divagante o repetitivo; no es un asistente funcional.
- Sin filtro de seguridad en la build M1: no debe usarse como oraculo ni en entornos donde se requiera moderacion.
- Licencia de vista previa de investigacion: los terminos de redistribucion no son definitivos; es necesario contactar con el propietario antes de replicar el modelo o usarlo comercialmente.
- Solo ingles y contexto de 2048 tokens, insuficiente para tareas de contexto largo.
- Dependencia de un fork no estandar de llama.cpp, lo que complica el despliegue fuera del ecosistema de la app.
- Riesgo de alucinacion elevado por la baja calidad del ajuste; no apto para produccion.
- Sin datos publicos de benchmarks ni de sesgos conocidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tesseract-rat/tesseract_100M_prerelease
- Coleccion de previews: https://huggingface.co/collections/tesseract-rat/preview
- Aplicacion Android: https://git.pvlb.dev/android/tesseract
- Fork del motor llama.cpp: https://git.pvlb.dev/ml-lab/llama.cpp

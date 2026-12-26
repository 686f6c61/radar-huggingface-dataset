# reaperdoesntknow/Qwen3.5-4B-Coder

## Resumen

Qwen3.5-4B-Coder es un checkpoint afinado de Qwen3.5-4B publicado por el usuario reaperdoesntknow sobre el modelo base unsloth/Qwen3.5-4B. La nomenclatura del repositorio indica una orientacion a generacion de codigo, pero la model card no documenta dataset de entrenamiento, receta de ajuste ni evaluacion de benchmarks, por lo que el nombre no debe interpretarse como evidencia de mejora en tareas de programacion.

El modelo se distribuye en pesos Safetensors troceados para Transformers y declara una arquitectura Qwen3_5ForConditionalGeneration con configuracion de texto y vision, lo que lo habilita para pipelines image-text-to-text. El recuento de parametros registrado en los metadatos del Hub es de 4.659.865.088, es decir, aproximadamente 4,66 mil millones de parametros, con licencia Apache-2.0 y etiquetado de idioma en ingles.

Su relevancia practica es limitada y de caracter experimental: la ficha no aporta resultados medibles, y su interes se reduce a servir como punto de partida evaluable localmente frente al modelo base, no como sustituto verificado de un asistente de codigo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (configuracion de texto y vision) |
| Parametros totales | 4.659.865.088 (aprox. 4,66 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (existe repositorio GGUF separado citado en la model card) |
| Idiomas soportados | ingles (segun metadatos del Hub) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (dos fragmentos mas indice de pesos) |

## Arquitectura y entrenamiento

La configuracion registrada en config.json corresponde a Qwen3_5ForConditionalGeneration, con subconfiguracion de texto y de vision, compatible con el pipeline image-text-to-text. El dtype configurado para el texto es bfloat16, valor de configuracion que no implica que todos los tensores almacenados compartan ese dtype; la plantilla original de exportacion etiquetaba el modelo como FP16 y la model card no hace una afirmacion uniforme sobre el dtype de los pesos.

La model card identifica Unsloth y Hugging Face TRL como herramientas de entrenamiento usadas en la exportacion original. No se documentan composicion del dataset, preprocesado, hiperparametros, duracion del entrenamiento ni criterios de seleccion de checkpoint. Tampoco se indica el uso de RLHF, DPO u otras tecnicas de alineacion.

## Capacidades

- Generacion de texto conversacional con plantilla de chat incluida en el repositorio.
- Orientacion declarada a asistencia de codigo, aunque no respaldada por benchmarks reproducibles.
- Entrada multimodal texto-imagen a nivel de arquitectura y pipeline (image-text-to-text); la model card advierte de que la configuracion de vision no acredita rendimiento probado en comprension de imagenes.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (modo de razonamiento explicito, audio, etc.): no disponible.

## Casos de uso

- Evaluacion comparativa local frente a unsloth/Qwen3.5-4B: cargar ambos checkpoints en el mismo entorno y medir sobre un conjunto propio de tareas de codigo para verificar si el ajuste aporta mejoras reales, dado que no existen benchmarks publicados.
- Prototipado de asistencia de codigo en cuadernos de experimentacion: completar funciones, sugerir refactorizaciones y generar pruebas unitarias mientras el equipo valida manualmente cada salida antes de integrarla.
- Banch de prompts y estudio de plantillas de chat: aprobar el chat template incluido y analizar su comportamiento frente a formatos alternativos en un pipeline de Transformers.
- Integracion inicial en TGI: al estar etiquetado como text-generation-inference y endpoints_compatible, sirve para desplegar un endpoint de pruebas internas con fines de benchmarking de infraestructura.
- Experimentacion multimodal de bajo coste: con ~4,66 B de parametros y configuracion de vision, permite explorar pipelines image-text-to-text con requisitos de hardware moderados, siempre que la calidad visual se evalue antes de cualquier uso.
- Generacion y revision educativa de fragmentos de codigo: util como apoyo en entornos de aprendizaje o documentacion interna, con revision obligatoria de las salidas por el riesgo de codigo incorrecto o inseguro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se incluye ninguna evaluacion reproducible de codigo, comparativa contra baselines ni evaluacion de seguridad.

## Requisitos de hardware

- VRAM en bfloat16/FP16: entorno a 9,3 GB solo para los pesos (4,66 B a 2 bytes por parametro), mas las reservas de activaciones y cache KV; no hay mediciones publicadas.
- VRAM estimada con cuantizacion de 8 bits: aproximadamente 4,7-5,5 GB; con 4 bits, aproximadamente 2,5-3,5 GB. Estimaciones derivadas del numero de parametros, no verificadas en la card.
- GPU recomendadas: no disponible en la informacion proporcionada; no hay datos de latencia ni throughput.
- Compatibilidad con GPU de consumo: previsiblemente cabe en tarjetas de 16-24 GB incluso en bfloat16 y en tarjetas de 8-12 GB con cuantizacion, segun las estimaciones anteriores; no hay confirmacion del autor.
- Opciones de despliegue: Transformers (con version compatible con la arquitectura Qwen3.5), text-generation-inference; la model card cita un repositorio GGUF separado para uso con llama.cpp u Ollama, aunque no acredita la revision de conversion exacta. vLLM no se menciona en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| reaperdoesntknow/Qwen3.5-4B-Coder | 4,66 B | no disponible | sin benchmarks publicados | Apache-2.0 | Hugging Face, safetensors |
| unsloth/Qwen3.5-4B (base) | no disponible en esta ficha | no disponible | no disponible | no disponible | Hugging Face |
| reaperdoesntknow/qwen3.5-4B-Code-GGUF | no disponible | no disponible | no disponible | no disponible | Hugging Face, GGUF |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Ausencia total de benchmarks y de evaluacion de seguridad: no hay evidencia de que el ajuste mejore la generacion de codigo respecto al modelo base.
- Riesgo de alucinacion y de codigo incorrecto, inseguro o incompatible con las dependencias del proyecto; revisar siempre las salidas antes de ejecutarlas.
- No ejecutar comandos ni codigo generado con acceso a secretos o sistemas de produccion sin revision previa.
- La configuracion de vision no acredita rendimiento probado en comprension de imagenes, segun la propia model card.
- Idioma declarado unicamente ingles; el comportamiento en castellano no esta documentado.
- Longitud de contexto no documentada en la informacion disponible.
- Requiere una version de Transformers compatible con la arquitectura Qwen3.5; la configuracion guardada registra Transformers 5.3.0 como procedencia, no como version minima probada.
- La relacion exacta con el repositorio GGUF separado no esta acreditada, ya que no se registra la revision de conversion.
- Licencia Apache-2.0 en metadatos, sin restricciones adicionales documentadas, pero sin declaracion del autor sobre condiciones de uso industrial o responsabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3.5-4B-Coder
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- Repositorio GGUF relacionado: https://huggingface.co/reaperdoesntknow/qwen3.5-4B-Code-GGUF

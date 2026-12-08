# yuh2/qwen3-0.6b-truyen-zh-vi-ONNX

## Resumen

yuh2/qwen3-0.6b-truyen-zh-vi-ONNX es una version cuantizada y fusionada del modelo Qwen3-0.6B de Alibaba, adaptada especificamente para traduccion de novelas web del chino al vietnamita. El autor (yuh2) ha generado los pesos en formato ONNX optimizados para ejecucion en navegador mediante WebGPU, usando la libreria transformers.js de Hugging Face. El repositorio tiene un tamano de 0,9 GB y el archivo fusionado principal ocupa 346,1 MB.

El modelo parte de la arquitectura transformer densa de Qwen3 en su variante mas pequena (0,6 mil millones de parametros), lo que lo hace apto para inferencia en cliente sin GPU dedicada. La especializacion en el par chino-vietnamita y en el dominio de la novela web (webnovel) sugiere un ajuste fino sobre el modelo base, aunque la model card no detalla el proceso de entrenamiento ni los datos utilizados.

Su relevancia radica en dos factores: por un lado, demuestra un flujo de trabajo completo de compilacion ONNX con `onnxruntime_genai.models.builder` orientado a WebGPU; por otro, ofrece una alternativa ligera y ejecutable en navegador para traduccion zh-vi de contenido literario serializado, un nicho con pocos modelos publicos especializados. La licencia no esta declarada en el repositorio, lo que limita su adopcion en produccion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), exportado a ONNX con GroupQueryAttention, SkipSimplifiedLayerNormalization y MatMulNBits |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4f16 (pesos de 4 bits, activaciones en float16) |
| Idiomas soportados | chino (zh), vietnamita (vi) |
| Licencia | no disponible |
| Formato de pesos | ONNX (archivo fusionado de 346,1 MB, 521 nodos) |
| Libreria de inferencia | transformers.js (WebGPU) |
| Tamano del repositorio | 0,9 GB |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3-0.6B, un transformer denso con atencion de consultas agrupadas (GroupQueryAttention), que en esta exportacion se ha fusionado y cuantizado a q4f16 mediante `onnxruntime_genai.models.builder`. El grafo resultante contiene 521 nodos e incorpora las optimizaciones SkipSimplifiedLayerNormalization y MatMulNBits, orientadas a reducir el coste computacional en WebGPU. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste ni si se aplicaron tecnicas de RLHF o DPO.

La model card unicamente documenta el proceso de compilacion y una prueba de humo (smoke test) con una frase en vietnamita como salida esperada. No se detalla la procedencia del corpus de novelas web chinas ni el volumen de pares de traduccion utilizados para el ajuste. Tampoco se especifican innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Traduccion de texto del chino al vietnamita, con especializacion en el registro y vocabulario de novelas web (xianxia, wuxia, romance serializado y generos afines).
- Generacion de texto autoregresiva estandar heredada del modelo base Qwen3.
- Inferencia en navegador mediante WebGPU a traves de transformers.js, sin necesidad de servidor.
- Ejecucion sobre ONNX Runtime con el grafo fusionado y cuantizado, lo que reduce el uso de memoria frente al modelo original.
- Soporte limitado a los idiomas zh y vi declarados; no se documentan capacidades multilingues adicionales.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en esta exportacion.

## Casos de uso

- Traduccion en el navegador de capitulos de novelas web: el modelo puede integrarse en una extension o lector web que traduzca texto chino a vietnamita en el cliente, sin enviar el contenido a un servidor, gracias al formato ONNX y a WebGPU.
- Prototipado de lectores bilingues: util para construir demos de lectura paralela zh-vi donde el usuario selecciona un parrafo y obtiene la traduccion al instante.
- Preprocesado editorial: traduccion asistida de borradores de novelas serializadas antes de la revision humana, aprovechando el ajuste al dominio webnovel.
- Investigacion sobre traduccion literaria de bajo coste: sirve como linea base ligera para comparar con modelos mayores en tareas zh-vi.
- Aplicaciones offline o con privacidad estricta: al ejecutarse en el dispositivo, es adecuado para entornos donde no se permite enviar texto a servicios en la nube.
- Educacion y aprendizaje de idiomas: generacion de traducciones de referencia para estudiantes de chino o vietnamita que trabajen con textos narrativos.
- Pruebas de concepto de inferencia ONNX en WebGPU: el repositorio documenta el flujo de compilacion y puede reutilizarse como plantilla para exportar otros modelos Qwen3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo fusionado q4f16 ocupa 346,1 MB, por lo que la inferencia requiere aproximadamente 0,5-1 GB de memoria, dependiendo del backend y del contexto.
- GPU recomendadas: cualquier GPU integrada o dedicada con soporte WebGPU (por ejemplo, Apple Silicon, Intel Arc, NVIDIA RTX serie 20 o superior, AMD RDNA2 o superior).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con WebGPU; tambien puede ejecutarse en CPU mediante ONNX Runtime, aunque con mayor latencia.
- Opciones de despliegue: transformers.js con WebGPU en navegador; ONNX Runtime GenAI en escritorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| yuh2/qwen3-0.6b-truyen-zh-vi-ONNX | 0,6 B | no disponible | zh, vi | no disponible | ONNX (q4f16) |
| Qwen/Qwen3-0.6B | 0,6 B | no disponible en esta ficha | multilingue | Apache 2.0 (modelo base) | safetensors |
| Helsinki-NLP/opus-mt-zh-vi | no disponible | no disponible | zh, vi | no disponible | safetensors |

La comparacion con el modelo base Qwen3-0.6B es directa en cuanto a parametros, pero esta exportacion anade la cuantizacion ONNX y el ajuste al dominio zh-vi. Frente a modelos especializados de traduccion como los de la familia OPUS-MT, la ventaja principal es la ejecucion en navegador via WebGPU, aunque no se dispone de datos de calidad comparativa.

## Limitaciones y advertencias

- La licencia no esta declarada, lo que impide confirmar si se permite el uso comercial; es un riesgo relevante para produccion.
- El modelo esta especializado en un unico par de idiomas (zh-vi) y en el dominio de novela web; su rendimiento fuera de ese registro es incierto.
- No se documentan datos de entrenamiento, evaluacion ni benchmarks, por lo que no es posible verificar la calidad de las traducciones.
- Riesgo de alucinacion y de deriva estilistica inherente a los modelos de 0,6 B, especialmente en textos largos o con terminologia especializada.
- La longitud de contexto no esta especificada; textos muy largos pueden truncarse o degradar la coherencia.
- El uso de cuantizacion q4f16 puede introducir perdida de precision frente al modelo en precision completa.
- Solo se ha validado con una prueba de humo (smoke test); no hay evidencia de robustez en produccion.
- El repositorio tiene muy pocas descargas (44) y ninguna valoracion, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yuh2/qwen3-0.6b-truyen-zh-vi-ONNX
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Libreria transformers.js: https://github.com/huggingface/transformers.js
- ONNX Runtime GenAI model builder: https://github.com/microsoft/onnxruntime-genai

# TonyAtAt9/Tony

## Resumen

Tony es una cuantizacion en formato GGUF del modelo SmolLM2-360M-Instruct, desarrollado originalmente por Hugging Face TB y redistribuido por el usuario TonyAtAt9 bajo licencia Apache 2.0. Se trata de un modelo de lenguaje de tipo transformer decoder-only con 361.821.120 parametros (aproximadamente 362 millones), disenado para generacion de texto conversacional y ajustado mediante instrucciones. Su interes practico reside en que, por su reducido tamano, puede ejecutarse en hardware muy modesto, incluyendo CPU y GPUs de gama de entrada, lo que lo hace util para prototipado rapido, entornos con recursos limitados y despliegues en el borde.

El modelo hereda las capacidades del SmolLM2-360M-Instruct, que forma parte de la familia SmolLM2 de Hugging Face, orientada a ofrecer modelos compactos con un rendimiento razonable en tareas de lenguaje general. Al estar cuantizado en GGUF, esta pensado para su uso con motores de inferencia como llama.cpp u Ollama, que permiten ejecutar el modelo en CPU o en GPUs consumer sin necesidad de infraestructura especializada.

Es relevante ahora porque los modelos de menos de 500 millones de parametros estan cobrando protagonismo en escenarios de inferencia local, asistentes embebidos y pipelines de bajo coste. No obstante, conviene senalar que este repositorio concreto presenta senales de baja madurez (cero descargas, cero likes, fecha de creacion futura en los metadatos y acceso restringido), por lo que debe tratarse con cautela y verificar su procedencia antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-360M-Instruct) |
| Parametros totales | 361.821.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF (niveles concretos no especificados) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 5.1 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a SmolLM2-360M-Instruct, un transformer decoder-only de aproximadamente 362 millones de parametros. SmolLM2 fue entrenado por Hugging Face TB sobre un corpus a gran escala de datos web y de codigo, con un proceso posterior de ajuste por instrucciones (SFT) y optimizacion por preferencias para mejorar la utilidad conversacional. No se dispone en la informacion proporcionada del numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni los metodos concretos de RLHF/DPO empleados.

Este repositorio en particular no aporta innovaciones tecnicas propias: es una redistribucion cuantizada del modelo base en formato GGUF. La cuantizacion reduce la precision de los pesos (tipicamente a 4, 5 u 8 bits) para disminuir el uso de memoria y acelerar la inferencia en CPU, a costa de una posible perdida de calidad. No se especifican en la informacion disponible los niveles de cuantizacion incluidos ni si se aplicaron tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, con formato de chat instruccional heredado del modelo base.
- Razonamiento basico y respuesta a preguntas de complejidad baja o media.
- Generacion de codigo sencillo y explicaciones tecnicas breves.
- Aritmetica y matematicas elementales, limitadas por el tamano del modelo.
- Soporte de conversaciones multi-turno dentro de la ventana de contexto del modelo base (no confirmada en esta ficha).
- Capacidad multilingue limitada: el modelo esta etiquetado unicamente para ingles.
- No se confirma soporte de tool calling, function calling ni razonamiento agéntico multi-paso en la informacion disponible.
- No dispone de vision, audio ni modo de razonamiento extendido (thinking) segun los datos proporcionados.

## Casos de uso

- Prototipado rapido de asistentes conversacionales: permite validar flujos de dialogo en local con llama.cpp u Ollama antes de migrar a modelos mayores, gracias a su reducido tamano y formato GGUF.
- Inferencia en CPU y dispositivos de borde: al tener unos 362 millones de parametros, puede ejecutarse en portatiles sin GPU dedicada, ideal para demos offline y entornos aislados.
- Generacion de texto auxiliar de bajo coste: resumenes cortos, reescritura de frases o clasificacion simple en pipelines donde el coste por token es critico.
- Educacion y experimentacion: util para estudiantes e investigadores que quieran estudiar el comportamiento de un modelo pequeno ajustado por instrucciones sin infraestructura costosa.
- Filtrado y preprocesado de datos: tareas de etiquetado ligero o generacion de metadatos en lotes donde no se requiere alta precision.
- Asistentes embebidos en aplicaciones de escritorio o moviles: integracion mediante llama.cpp para funciones de autocompletado o ayuda contextual en ingles.
- Base para fine-tuning ligero: punto de partida para adaptaciones especificas de dominio con recursos computacionales modestos, dado su tamano y licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de evaluacion propias, y no se dispone de datos verificados de MMLU, HumanEval, GSM8K u otras pruebas para esta cuantizacion concreta.

## Requisitos de hardware

- VRAM estimada para inferencia: en cuantizacion de 4 bits, el modelo ocuparia aproximadamente 0,2-0,3 GB de pesos, mas overhead de contexto; en 8 bits, alrededor de 0,4 GB. Cifras orientativas segun el numero de parametros, no confirmadas para este repositorio.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) puede ejecutarlo con holgura; tambien funciona en GPUs integradas y en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de memoria libre, e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y otros motores compatibles con GGUF. No se confirma compatibilidad con vLLM o TGI para este formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera una latencia baja en CPU y muy baja en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tony (este repo) | 361,8 M | no disponible | Apache 2.0 | GGUF | Cuantizacion de SmolLM2-360M-Instruct, acceso restringido |
| SmolLM2-360M-Instruct | 361,8 M | no disponible en esta ficha | Apache 2.0 | safetensors | Modelo base original de Hugging Face TB |
| Qwen2.5-0.5B-Instruct | ~494 M | 32.768 tokens (segun model card publica) | Apache 2.0 | safetensors, GGUF | Alternativa algo mayor con buen soporte multilingue |
| Llama 3.2-1B-Instruct | ~1,24 B | 128.000 tokens (segun model card publica) | Llama 3.2 Community License | safetensors, GGUF | Mayor capacidad, licencia con restricciones |

La comparativa se basa en caracteristicas publicas de los modelos citados; los datos de contexto de SmolLM2-360M-Instruct no se han verificado en la informacion proporcionada para esta ficha.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar, lo que anade friccion a su uso automatizado.
- Senales de baja madurez del repositorio: cero descargas, cero likes, fecha de creacion futura en los metadatos y ausencia de documentacion tecnica detallada; conviene verificar la integridad de los pesos antes de usarlos.
- Modelo unicamente en ingles: no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinacion elevado: con unos 362 millones de parametros, la fiabilidad factual es limitada y puede inventar datos con facilidad.
- Ventana de contexto no confirmada: no se dispone del dato, por lo que no debe asumirse un contexto largo.
- Capacidades limitadas de razonamiento, matematicas y codigo: adecuado para tareas simples, no para aplicaciones que exijan alta precision.
- Posible perdida de calidad por cuantizacion: al ser un GGUF sin especificar el nivel, el rendimiento puede degradarse respecto al modelo base en safetensors.
- Licencia Apache 2.0 permisiva para uso comercial, pero la responsabilidad sobre la procedencia y calidad de esta redistribucion recae en el usuario.
- No se confirma soporte de tool calling ni de comportamiento agéntico, por lo que no deberia emplearse en pipelines que dependan de estas funciones sin validacion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TonyAtAt9/Tony
- Modelo base (SmolLM2-360M-Instruct): https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Familia SmolLM2 de Hugging Face: https://huggingface.co/HuggingFaceTB

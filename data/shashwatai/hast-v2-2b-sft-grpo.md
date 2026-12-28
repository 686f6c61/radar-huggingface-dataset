# shashwatai/Hast-v2-2B-SFT-GRPO

## Resumen

Hast-v2-2B-SFT-GRPO es un adaptador LoRA publicado por el usuario shashwatai sobre el modelo base Qwen/Qwen3.5-2B. Se distribuye como repositorio PEFT de 0,1 GB con pesos en safetensors y está orientado a generación de texto conversacional (`text-generation`, `conversational`). El nombre sugiere un ajuste secuencial de SFT seguido de GRPO, aunque la model card no documenta el proceso de entrenamiento.

La ficha no aporta información sustantiva: la model card es la plantilla por defecto de Hugging Face con todos los campos marcados como "More Information Needed", sin licencia declarada, sin idiomas especificados y sin resultados de evaluación. El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y fue creado el 28 de diciembre de 2026. Se trata, por tanto, de un adaptador experimental sin validación pública.

Para evaluarlo en producción sería necesario consultar la documentación del modelo base Qwen3.5-2B, aplicar el adaptador con PEFT sobre dicho checkpoint y realizar una evaluación propia, ya que no existe evidencia publicada de calidad, sesgos ni comportamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adapter LoRA (PEFT) sobre transformer Qwen/Qwen3.5-2B |
| Parametros totales | No disponible para el adaptador; modelo base denominado "2B" |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT); libreria peft, transformers |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango que modifica los pesos de un modelo base Qwen3.5-2B, cargado mediante la librería PEFT (framework PEFT 0.21.2 según la model card). El tamaño del repositorio, 0,1 GB, es coherente con un conjunto de matrices LoRA en precisión estándar, no con un modelo completo. No se especifican rango, módulos objetivo, ni si el adaptador se fusiona con el base.

El sufijo del nombre, "SFT-GRPO", sugiere un ajuste supervisado seguido de optimización de política con Group Relative Policy Optimization, pero la model card no aporta datos sobre el dataset, el número de tokens de entrenamiento, hiperparámetros, recompensas ni configuración de refuerzo. Tampoco se documentan innovaciones técnicas asociadas. Cualquier afirmación sobre el procedimiento sería especulativa.

## Capacidades

- Generación de texto conversacional, según la etiqueta `conversational` del repositorio.
- Hereda las capacidades del modelo base Qwen3.5-2B, que no están documentadas en este repositorio.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Experimentación en investigación sobre ajuste fino: el adaptador permite reproducir y comparar el efecto de LoRA + SFT + GRPO sobre un Qwen3.5-2B sin partir de un entrenamiento completo.
- Prototipado de asistentes conversacionales en local: al ser un adaptador de 0,1 GB, se puede cargar sobre el base en una GPU de gama media para pruebas de diálogo multi-turno.
- Evaluación comparativa de técnicas de alineación: sirve como punto de partida para medir diferencias entre el base y la versión ajustada con SFT y GRPO en tareas de instrucciones.
- Ajuste incremental en dominios específicos: dado su tamaño reducido, el adaptador puede servir como base para continuar el entrenamiento LoRA con datasets propios, siempre que se documente la licencia del modelo base.
- Integración en pipelines de generación de texto: mediante `transformers` + PEFT se puede incorporar a un servicio de inferencia que ya cargue Qwen3.5-2B.
- Banco de pruebas para cuantización: permite estudiar cómo afecta la cuantización del modelo base (GGUF, int8, int4) al comportamiento del adaptador LoRA fusionado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para el adaptador: aproximadamente 0,1 GB adicionales sobre la huella del modelo base Qwen3.5-2B.
- VRAM estimada del base (referencia para un modelo de 2B parámetros): en torno a 4 GB en fp16/bf16, alrededor de 2 GB en cuantización int8 y 1-1,5 GB en int4; cifras orientativas, no publicadas en el repositorio.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para el modelo en fp16; A100, H100 o RTX 4090 son sobradas para esta escala.
- Caber en GPU de consumo: previsiblemente sí en RTX 3060/4060 con cuantización, y en RTX 4090 sin problema; confirmar con pruebas reales.
- Opciones de despliegue: `transformers` con PEFT (forma nativa del adaptador); vLLM, llama.cpp, Ollama o TGI no soportan adaptadores LoRA PEFT de forma directa sin fusionar o convertir.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada adaptadores o modelos comparables de la misma categoría con datos de rendimiento, contexto o licencia.

## Limitaciones y advertencias

- La model card es la plantilla vacía: no hay información sobre licencia, idiomas, datos ni evaluación.
- Licencia no disponible: no se puede asumir uso comercial hasta verificar la licencia tanto del adaptador como del modelo base Qwen3.5-2B.
- Riesgo de alucinación desconocido y no evaluado; sin benchmarks ni pruebas de seguridad.
- El adaptador requiere el modelo base para funcionar; su comportamiento depende íntegramente de las capacidades y sesgos de Qwen3.5-2B.
- El proceso de entrenamiento (SFT y GRPO) no está documentado: se desconoce el dataset, la longitud de contexto efectiva y si hubo desalineaciones.
- Repositorio recién creado, con 0 descargas y 0 likes: no hay evidencia de uso ni de mantenimiento.
- No hay soporte documentado para tool calling, agentes ni capacidades multimodales; su existencia en el ajuste no está verificada.

## Enlaces

- Hugging Face: https://huggingface.co/shashwatai/Hast-v2-2B-SFT-GRPO
- Paper de PEFT citado en los tags (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B

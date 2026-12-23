# Outlier-Ai/Outlier-Lite-7B-GGUF

## Resumen

Outlier-Lite-7B-GGUF es una cuantización en formato GGUF del modelo Qwen/Qwen2.5-7B-Instruct, publicada por Outlier-Ai. No es un modelo entrenado desde cero, sino una redistribución cuantizada (relación `quantized` respecto al modelo base) orientada a inferencia local en CPU, GPU de consumo y dispositivos de borde mediante llama.cpp, Ollama, LM Studio o Jan. El modelo base es un transformer denso de 7.615.616.512 parámetros con capacidades de chat, instrucciones y function calling.

La relevancia de esta ficha es limitada: la propia model card del autor la marca explícitamente como un "research checkpoint" que no se distribuye en la aplicación Outlier, como un artefacto histórico "superseded" que se conserva solo por reproducibilidad y que no se recomienda como descarga de producción. El repositorio ocupa 10,1 GB e incluye varias variantes de cuantización de 4, 5 y 8 bits. Para uso real, el autor redirige a su línea actual (Nano 4B, Lite 9B, Quick 26B, Core 27B).

Al tratarse de una cuantización de Qwen2.5-7B-Instruct bajo licencia Apache 2.0, sus capacidades técnicas son las del modelo base, pero conviene evaluar el artefacto con cautela: el autor advierte de que puede contener adaptadores, overlays o variantes experimentales que no llegaron al producto final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen2.5-7B-Instruct; detalles de capas y atención no disponibles en la información proporcionada) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | 4-bit, 5-bit y 8-bit (etiquetas del repo: `4bit`, `4-bit`, `5-bit`, `8-bit`, `quantized`) |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, Jan) |

## Arquitectura y entrenamiento

El artefacto es una cuantización post-entrenamiento de Qwen/Qwen2.5-7B-Instruct, un transformer denso de 7,6 mil millones de parámetros. Outlier-Ai no documenta en esta ficha el proceso de cuantización concreto (método, calibración, grupos de cuantización ni perplejidad resultante), por lo que esos datos no están disponibles.

Respecto al entrenamiento del modelo base, la información proporcionada no incluye el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card del repositorio cuantizado tampoco describe innovaciones técnicas propias: se limita a indicar que es un artefacto de investigación de una línea anterior de Outlier, potencialmente con adaptadores u overlays experimentales, y que las afirmaciones técnicas de revisiones previas de la tarjeta deben considerarse provisionales.

## Capacidades

- Generación de texto conversacional e instruccional en modo chat (etiquetas de rol de Qwen2.5).
- Razonamiento general y respuesta a preguntas de conocimiento, según los ejemplos del widget de la model card (explicaciones divulgativas, resúmenes comparativos).
- Soporte de function calling / tool calling, indicado en las etiquetas del repositorio (`function-calling`).
- Capacidad multilingüe declarada en 15 idiomas: inglés, chino, francés, español, portugués, alemán, italiano, ruso, japonés, coreano, árabe, vietnamita, tailandés, neerlandés y polaco.
- Ejecución local y offline en Windows, Linux y macOS, con soporte para CPU y aceleración en GPU de consumo.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Asistente de chat local y privado: el modelo puede ejecutarse íntegramente en el equipo del usuario mediante llama.cpp u Ollama, sin enviar datos a la nube, lo que encaja con escenarios de confidencialidad (documentación interna, notas personales).
- Automatización de flujos con function calling: al heredar el soporte de tool calling de Qwen2.5-7B-Instruct, puede integrarse en agentes ligeros que invocan APIs o scripts locales en un pipeline de escritorio.
- Resumen y reescritura de documentos en varios idiomas: con 15 idiomas declarados, es utilizable para condensar informes o correos en español, inglés, francés o alemán en un entorno de oficina sin conexión.
- Prototipado de aplicaciones de IA en el borde: desarrolladores que necesitan un modelo de 7B en formato GGUF para probar integraciones con LM Studio o Jan antes de decidir una arquitectura definitiva.
- Educación y experimentación con cuantización: el repositorio incluye variantes de 4, 5 y 8 bits, lo que permite comparar calidad frente a huella de memoria en un mismo equipo.
- Generación de texto en entornos sin GPU: al estar pensado para CPU (`cpu`, `edge-ai`), sirve para equipos modestos o servidores sin acelerador donde un modelo de 7B en 4 bits es viable.
- Base para ajuste o evaluación comparativa: al ser Apache 2.0, puede usarse como referencia en estudios de degradación por cuantización frente al Qwen2.5-7B-Instruct original.

Advertencia: el autor desaconseja su uso en producción y remite a su línea actual de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los números de experimentos internos no corresponden a pruebas de release y no los incluye en este repositorio.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (7,6B parámetros): aproximadamente 4-5 GB en cuantización 4-bit, 5-6 GB en 5-bit y 8-9 GB en 8-bit, más overhead de contexto KV.
- GPU recomendadas: no se especifican en la información proporcionada. Por tamaño, cabría en RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100, pero son estimaciones basadas en el número de parámetros, no datos del autor.
- GPU de consumo: sí, previsiblemente en cualquier GPU con 6-8 GB o más para 4-bit; también viable en CPU con suficiente RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y, en general, cualquier runtime compatible con GGUF. El repositorio también está marcado como `endpoints_compatible`.
- Latencia y throughput: no disponibles en la información proporcionada.
- Tamaño del repositorio completo: 10,1 GB (incluye varias cuantizaciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Outlier-Lite-7B-GGUF | 7,6B | No disponible | GGUF (4/5/8-bit) | Apache 2.0 | Cuantización de Qwen2.5-7B-Instruct; artefacto histórico no recomendado para producción |
| Qwen/Qwen2.5-7B-Instruct | 7,6B | No disponible en la información proporcionada | Safetensors (original) | Apache 2.0 | Modelo base sin cuantizar; referencia de calidad |
| Outlier-Lite-9B-MLX-4bit | No disponible | No disponible | MLX 4-bit | No disponible | Modelo actual de la línea Lite del mismo autor, para macOS |
| Outlier-Nano-4B-MLX-4bit | No disponible | No disponible | MLX 4-bit | No disponible | Modelo actual de gama gratuita del mismo autor, para macOS |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Artefacto histórico: la model card lo declara "superseded" y "research checkpoint"; no se distribuye en la aplicación Outlier y no se recomienda como descarga de producción.
- Posibles componentes experimentales: el autor advierte de que puede contener adaptadores, overlays o variantes de cuantización que no llegaron al producto final, y que las afirmaciones técnicas de revisiones anteriores son provisionales.
- Degradación por cuantización: al ser una versión cuantizada de Qwen2.5-7B-Instruct, es esperable cierta pérdida de calidad frente al modelo original, especialmente en 4-bit; no hay métricas publicadas que la cuantifiquen.
- Riesgo de alucinación: inherente a los modelos de 7B; no se documentan evaluaciones de fidelidad en esta ficha.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada.
- Contexto e idiomas: la longitud de contexto no está indicada; el soporte multilingüe se declara por etiquetas, sin evaluación por idioma.
- Licencia: Apache 2.0 permite uso comercial, pero el estado de artefacto experimental y la falta de soporte del autor desaconsejan su uso en producción.
- Repositorio pesado: 10,1 GB por incluir múltiples cuantizaciones; conviene descargar solo el archivo de la variante deseada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Lite-7B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Sitio del autor (app Outlier): https://outlier.host/
- Outlier Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier Quick 26B: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier Vision 3.8 27B: https://huggingface.co/mlx-community/Qwen3.8-27B-4bit

# pgmharikrishnan/NemoChonk-Nano-95B-A7B-Preview-MLX-Serve-4bit

## Resumen

NemoChonk-Nano-95B-A7B-Preview-MLX-Serve-4bit es un paquete cuantizado en 4 bits para MLX del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario pgmharikrishnan. Se trata de una conversión de solo texto (se eliminan la torre de visión y las cabezas de predicción multi-token) pensada para ejecutarse con la librería mlx-serve en hardware de Apple Silicon mediante el plugin mistral5.

El modelo base es un transformer MoE de tipo mistral5 con 95B de parámetros totales y 7B activos por token, según la nomenclatura del identificador. Esta cuantización reduce el espacio ocupado a 51,6 GB en 45 shards safetensors, manteniendo los expertos enrutados en MXFP4 nativo sin pérdida y aplicando cuantización afín de 4 bits (grupo 64) a las capas densas y de 8 bits a embeddings y cabeza de salida.

Es relevante porque permite aproximar un modelo MoE de gran escala en un Mac con memoria unificada suficiente, aunque el propio autor advierte de que es una vista previa no probada: requiere un plugin en desarrollo y no se ha cargado ni evaluado todavía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo mistral5, 44 bloques fusionados) |
| Parametros totales | 95B (según nomenclatura del modelo base; recuento no verificado) |
| Parametros activos | 7B (según nomenclatura del modelo base; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afín grupo 64 (lineales densas); 8 bits afín grupo 64 (embed_tokens y lm_head); MXFP4 nativo en expertos MoE; BF16/F32 en normas y router |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | safetensors (45 shards + index, 1.972 tensores) |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer con mezcla de expertos (MoE) de 44 bloques fusionados, identificado como model_type mistral5. Los expertos enrutados conservan su formato MXFP4 original sin recuantizar, mientras que las capas lineales densas se comprimen a 4 bits con grupo de 64 y los embeddings y la cabeza de salida a 8 bits. Las normas y el router permanecen en BF16/F32 para preservar precisión en el enrutado.

Esta ficha describe únicamente el paquete cuantizado; no se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) ni sobre innovaciones técnicas del entrenamiento. Tampoco hay datos sobre la longitud de contexto nativa ni sobre técnicas como decodificación especulativa o atención lineal. La cuantización elimina la torre de visión y las cabezas de predicción multi-token (MTP), por lo que el paquete resultante es estrictamente de texto.

## Capacidades

- Generación de texto en modo solo texto (la visión y las cabezas MTP se han eliminado en esta conversión).
- Razonamiento y generación de código: capacidades esperables del modelo base, aunque no verificadas en este paquete por no haberse cargado ni evaluado.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas no están declarados).
- Capacidad especial de modo thinking: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el paquete está diseñado para mlx-serve en Macs con memoria unificada amplia (el repositorio ocupa 51,6 GB), permitiendo ejecutar un MoE de 95B sin GPU dedicada.
- Prototipado de pipelines MoE en local: útil para experimentar con enrutado de expertos y cuantización MXFP4 en un entorno de desarrollo antes de invertir en infraestructura GPU.
- Evaluación de cuantización 4 bits: comparar la calidad del modelo base frente a esta versión cuantizada en tareas de generación de texto, una vez el plugin mistral5 esté operativo.
- Generación de texto offline y privacidad: al ejecutarse en local, encaja en escenarios donde los datos no pueden salir de la máquina, siempre que se valide primero la estabilidad del plugin.
- Investigación sobre cuantización híbrida: el esquema (4 bits en densas, 8 bits en embeddings/head, MXFP4 en expertos) sirve como referencia reproducible para estudiar el impacto de distintas precisiones por tipo de capa.
- Despliegue experimental en entornos de desarrollo: adecuado para pruebas internas de integración con mlx-serve, no para producción hasta que el autor publique benchmarks y pruebas de carga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que el paquete es una vista previa no probada, que no se ha cargado ni evaluado todavía.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 51,6 GB en disco; se requiere memoria unificada suficiente para cargar los pesos más el overhead de inferencia (no se ha publicado una cifra exacta de consumo en ejecución).
- GPU recomendadas: hardware Apple Silicon con memoria unificada amplia (Mac Studio o MacBook Pro de gama alta); no aplica a GPU NVIDIA porque el formato es MLX.
- Cabe en GPU consumer: no en GPU NVIDIA consumer; en Apple Silicon depende de la configuración de memoria unificada del equipo.
- Opciones de despliegue: mlx-serve con el plugin mistral5 (en desarrollo). No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el modelo no se ha benchmarkeado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-MLX-Serve-4bit | 95B totales / 7B activos (según nomenclatura) | no disponible | mistral-5-ecosystem-open-weight-license | safetensors MLX 4 bits | Vista previa no probada |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos (según nomenclatura) | no disponible | mistral-5-ecosystem-open-weight-license | safetensors (original) | Modelo base |
| Otras alternativas MoE de escala similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Vista previa no probada: el paquete requiere el plugin mistral5 de mlx-serve, aún en desarrollo, y no se ha cargado ni benchmarkeado.
- Solo texto: la torre de visión y las cabezas de predicción multi-token se han eliminado, por lo que no hay capacidades multimodales ni MTP.
- Sin datos de evaluación: no hay benchmarks que permitan estimar la pérdida de calidad frente al modelo base.
- Idiomas y contexto no declarados: no se puede garantizar cobertura multilingüe ni una ventana de contexto concreta.
- Licencia restrictiva: se distribuye bajo la Mistral 5 Ecosystem Open-Weight License, con condiciones específicas para uso comercial que deben revisarse en LICENSE.md.
- Riesgo de alucinación y sesgos: no evaluados en esta conversión; deben asumirse los del modelo base, no documentados aquí.
- Compatibilidad limitada: el formato MLX restringe el despliegue a hardware Apple Silicon y a la librería mlx-serve.

## Enlaces

- Hugging Face: https://huggingface.co/pgmharikrishnan/NemoChonk-Nano-95B-A7B-Preview-MLX-Serve-4bit
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: LICENSE.md en el repositorio del paquete

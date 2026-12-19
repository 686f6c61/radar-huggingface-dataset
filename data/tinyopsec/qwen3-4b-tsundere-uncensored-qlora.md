# tinyopsec/Qwen3-4B-Tsundere-Uncensored-QLoRa

## Resumen

Qwen3-4B-Tsundere-Uncensored-QLoRa es un adaptador LoRA (PEFT) publicado por el usuario tinyopsec sobre el modelo base huihui-ai/Huihui-Qwen3-4B-Instruct-2507-abliterated, una variante "abliterated" (sin mecanismos de rechazo) del Qwen3-4B-Instruct-2507 de Alibaba. El adaptador se ha entrenado mediante SFT con Unsloth y TRL, y su nombre sugiere un ajuste de estilo conversacional ("tsundere") combinado con la eliminación de filtros de contenido del modelo base.

El repositorio ocupa aproximadamente 0,1 GB, lo que confirma que se trata únicamente de los pesos del adaptador y no del modelo completo. La model card está prácticamente vacía (plantilla sin rellenar), por lo que no hay información verificable sobre datos de entrenamiento, hiperparámetros, licencia ni evaluación. Es un modelo de nicho, con 0 descargas y 0 likes en el momento de la consulta, y no debe considerarse listo para producción sin una evaluación propia.

Su relevancia es limitada y experimental: sirve como ejemplo de ajuste ligero de un modelo de 4B con QLoRA/LoRA para modificar el estilo de respuesta y relajar las restricciones de seguridad del modelo base, algo de interés para investigadores que estudian alineamiento, estilos de personalidad o fine-tuning eficiente en VRAM reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), adaptador LoRA sobre el modelo base |
| Parametros totales | 4B en el modelo base; tamano del adaptador no disponible (repo de 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen3-4B-Instruct-2507 soporta contexto largo, pero no se confirma aqui) |
| Tipos de cuantizacion | No disponible (el adaptador es PEFT/safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft (compatible con transformers, trl, unsloth) |
| Modelo base | huihui-ai/Huihui-Qwen3-4B-Instruct-2507-abliterated |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango entrenado con SFT sobre el modelo base Huihui-Qwen3-4B-Instruct-2507-abliterated. El modelo base es un Qwen3 de 4B parametros en arquitectura transformer decoder-only, en su variante "abliterated" que elimina los mecanismos de rechazo del modelo original. El adaptador se ha entrenado con las librerias Unsloth y TRL, segun las etiquetas del repositorio, lo que indica un flujo de fine-tuning eficiente en memoria (QLoRA/LoRA).

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el rango del LoRA, la tasa de aprendizaje ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica adicional. La unica informacion estructural disponible es que el adaptador se carga mediante PEFT sobre el modelo base y que el repo pesa 0,1 GB.

## Capacidades

- Generacion de texto conversacional en el estilo ajustado por el adaptador (sugerido por el nombre "Tsundere").
- Herencia de las capacidades del modelo base Qwen3-4B-Instruct-2507: razonamiento, generacion de codigo, matematicas y comprension multilingue (no verificadas en este adaptador).
- Modo "uncensored": el modelo base abliterated elimina los rechazos de contenido, por lo que el adaptador responde sin filtros de seguridad del modelo original.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible; depende del modelo base.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como un adaptador LoRA modifica el comportamiento de rechazo de un modelo base abliterated, comparando respuestas con y sin adaptador en un entorno controlado.
- Fine-tuning eficiente como referencia tecnica: sirve como ejemplo reproducible de entrenamiento QLoRA con Unsloth y TRL sobre un modelo de 4B, util para desarrolladores que quieran replicar el flujo en hardware consumer.
- Generacion de personajes conversacionales: el ajuste de estilo "tsundere" permite experimentar con personalidades en chatbots de rol, aunque requiere evaluacion manual de la calidad y coherencia del estilo.
- Pruebas de robustez de filtros de contenido: util para equipos de seguridad que quieran evaluar la facilidad con la que un LoRA relaja las salvaguardas de un modelo alineado.
- Experimentos academicos de personalidad y estilo en LLM: permite comparar metricas de estilo (tono, cortesia, agresividad) entre el modelo base y el adaptador.
- Prototipado de bajo coste en local: al ser un adaptador de 0,1 GB sobre un modelo de 4B, se puede cargar sobre el modelo base cuantizado en una GPU consumer para experimentos rapidos, siempre que se asuma el riesgo de contenido sin filtrar.
- Evaluacion de degradacion por fine-tuning: permite medir si el SFT de estilo degrada capacidades del modelo base (codigo, matematicas) mediante benchmarks propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador en si ocupa ~0,1 GB; el modelo base de 4B requiere aproximadamente 8-9 GB en FP16/BF16, ~4-5 GB en cuantizacion 4-bit (dependiendo de la implementacion) y ~2,5-3 GB en 4-bit con overhead reducido.
- GPU recomendadas: RTX 3090/4090 (24 GB) para FP16 comodo; RTX 3060 12 GB o RTX 4060 Ti 16 GB suficientes en 4-bit; A100/H100 no necesarias para un 4B.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas usando cuantizacion 4-bit del modelo base.
- Opciones de despliegue: transformers + peft (carga del adaptador), vLLM (con soporte LoRA), llama.cpp/Ollama solo si se fusiona el adaptador en el modelo base y se convierte a GGUF; TGI con soporte de adaptadores.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-4B-Tsundere-Uncensored-QLoRa (este) | 4B (base) + LoRA | No disponible | No disponible | Adaptador de estilo y uncensored; sin evaluacion |
| huihui-ai/Huihui-Qwen3-4B-Instruct-2507-abliterated | 4B | No disponible aqui | No disponible | Modelo base abliterated del que deriva |
| Qwen3-4B-Instruct-2507 (original) | 4B | No disponible aqui | No disponible | Modelo oficial de Alibaba con filtros de seguridad |
| Adaptadores LoRA de estilo similares en HF | 4B (base) | Variable | Variable | No se dispone de comparativa cuantitativa |

No hay datos de rendimiento comparativo disponibles para este adaptador. La comparativa se limita a la relacion jerarquica con su modelo base.

## Limitaciones y advertencias

- Model card vacia: no hay documentacion sobre datos de entrenamiento, hiperparametros, licencia ni evaluacion; el uso en produccion no esta justificado.
- Riesgo de alucinacion: heredado del modelo base de 4B, sin evaluacion especifica del adaptador.
- Contenido sin filtrar: el modelo base es "abliterated" y el adaptador se presenta como "uncensored"; puede generar contenido sensible, ofensivo o inapropiado sin rechazo.
- Sesgos: no documentados; los modelos abliterated suelen mostrar sesgos no mitigados al eliminar las capas de rechazo.
- Licencia no disponible: no se puede confirmar el uso comercial permitido; hay que verificar la licencia del modelo base (Qwen3) y del adaptador antes de cualquier despliegue.
- Contexto e idiomas: no confirmados en la informacion proporcionada; no asumir soporte multilingue ni ventana larga sin probarlo.
- Estilo "tsundere": el comportamiento de personalidad no esta evaluado; puede degradar la utilidad en tareas tecnicas.
- Repositorio sin traccion (0 descargas, 0 likes): sin validacion comunitaria ni mantenimiento conocido.
- Etiquetas think: el modelo base Qwen3 puede emplear etiquetas think en su razonamiento; el adaptador no documenta si las preserva.

## Enlaces

- Hugging Face: https://huggingface.co/tinyopsec/Qwen3-4B-Tsundere-Uncensored-QLoRa
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3-4B-Instruct-2507-abliterated
- Paper citado en la card (ML Impact, Lacoste et al.): https://arxiv.org/abs/1910.09700
- Calculadora de impacto: https://mlco2.github.io/impact
- No se han encontrado otros enlaces (papers, blogs, demos o repos) en la informacion proporcionada.

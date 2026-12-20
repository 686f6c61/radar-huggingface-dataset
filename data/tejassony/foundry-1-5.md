# tejassony/foundry-1.5

## Resumen

Foundry-1.5 es un ajuste fino (fine-tuning) del modelo Qwen2.5-Coder-7B-Instruct en su variante cuantizada a 4 bits (bnb-4bit), publicado por el usuario tejassony en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de generacion de texto orientado a codigo, derivado de la familia Qwen2.5-Coder de Alibaba, y entrenado mediante las herramientas de Unsloth y TRL, segun indica la model card.

El modelo se distribuye en formato safetensors dentro de un repositorio de aproximadamente 0,2 GB, lo que es coherente con pesos cuantizados a 4 bits de un modelo de 7B. La informacion publicada es muy escasa: la model card es la plantilla por defecto de Unsloth y no documenta el dataset de ajuste, hiperparametros, ni resultados de evaluacion. El modelo registra 0 descargas y 0 likes en el momento de la consulta, y fue creado el 20 de diciembre de 2026.

Su relevancia es limitada por ahora: se trata de un experimento de fine-tuning personal sobre una base solida (Qwen2.5-Coder-7B), pero sin documentacion tecnica que permita evaluar que aporta respecto al modelo base. Resulta util como ejemplo de pipeline de ajuste con Unsloth/TRL y como base para quien quiera reproducir o continuar el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), segun el tag `qwen2` |
| Parametros totales | 7B (heredados del modelo base Qwen2.5-Coder-7B-Instruct); no se detalla el conteo exacto tras el ajuste |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-Coder-7B soporta hasta 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | Base cuantizada a 4 bits (bnb-4bit); pesos publicados en safetensors, tamano de repo 0,2 GB |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 de Qwen2.5-Coder-7B-Instruct: un transformer decoder-only con atencion por ventanas deslizantes y atencion completa combinadas, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). El ajuste se realizo sobre la version cuantizada a 4 bits (`unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit`), lo que sugiere un entrenamiento con QLoRA o tecnicas equivalentes de bajo rango sobre pesos cuantizados.

Segun la model card, el entrenamiento se llevo a cabo con Unsloth (que la propia tarjeta describe como "2x faster") y con la libreria TRL de Hugging Face. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, la duracion del ajuste, los hiperparametros (rango LoRA, learning rate, epochs) ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica adicional mas alla del propio pipeline de Unsloth.

## Capacidades

- Generacion de texto y codigo en ingles, heredadas del modelo base Qwen2.5-Coder-7B-Instruct.
- Razonamiento sobre codigo: el modelo base esta especializado en tareas de programacion (generacion, completado, explicacion y depuracion).
- Soporte de tool calling y function calling: el modelo base Qwen2.5-Coder-Instruct lo soporta, aunque no se documenta explicitamente en esta ficha si el ajuste lo preserva.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language: en`; el modelo base soporta mas idiomas, pero no se confirma en este ajuste.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Asistente de programacion en IDE: el modelo puede integrarse como backend de autocompletado y generacion de funciones en ingles, aprovechando la especializacion en codigo de Qwen2.5-Coder-7B. Adecuado para entornos donde se prioriza un modelo pequeno y cuantizado.
- Generacion de tests unitarios: dado un fragmento de codigo, el modelo puede producir casos de prueba en lenguajes como Python o JavaScript, tarea para la que el modelo base esta entrenado.
- Explicacion y documentacion de codigo: convertir funciones o modulos en comentarios y documentacion tecnica en ingles, util en revisiones de codigo automatizadas.
- Prototipado rapido de scripts: generar scripts de automatizacion o de procesamiento de datos a partir de descripciones en lenguaje natural, con la ventaja de un despliegue ligero en GPU de consumo.
- Fine-tuning experimental y reproduccion de pipelines: sirve como ejemplo reproducible de ajuste con Unsloth y TRL sobre un modelo cuantizado a 4 bits, util para investigadores que quieran validar su flujo de entrenamiento.
- Evaluacion comparativa de ajustes: al estar disponible en safetensors y ser compatible con transformers y text-generation-inference, puede usarse como punto de partida en estudios que comparen el efecto de distintos datasets de ajuste sobre Qwen2.5-Coder-7B.
- Despliegue en entornos con recursos limitados: el tamano de 0,2 GB en 4 bits permite ejecutarlo en GPU de consumo, aunque la falta de documentacion sobre calidad recomienda validarlo antes de usarlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-5 GB en cuantizacion 4 bits (coherente con un modelo de 7B cuantizado); en fp16 serian necesarios unos 14-15 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con al menos 6-8 GB de VRAM en 4 bits (por ejemplo RTX 3060, RTX 4060 Ti, RTX 4070).
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), y potencialmente llama.cpp u Ollama si se convierte a GGUF, aunque no se confirma en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| tejassony/foundry-1.5 | 7B (base) | No disponible | Apache 2.0 | Hugging Face, 0 descargas | Ajuste personal sin documentar |
| Qwen2.5-Coder-7B-Instruct (modelo base) | 7B | 32.768 tokens (segun documentacion publica del base) | Apache 2.0 | Hugging Face, ampliamente usado | Modelo oficial de Alibaba, con benchmarks publicados |
| Qwen2.5-Coder-7B-Instruct-bnb-4bit (Unsloth) | 7B | 32.768 tokens (segun documentacion publica del base) | Apache 2.0 | Hugging Face | Version cuantizada a 4 bits del base, sobre la que se ajusto foundry-1.5 |
| DeepSeek-Coder-6.7B-Instruct | 6.7B | 16.384 tokens (segun documentacion publica) | Licencia propia de DeepSeek | Hugging Face | Alternativa de tamano similar especializada en codigo |

La comparativa se basa en datos publicos de los modelos base; no hay benchmarks del ajuste foundry-1.5 que permitan afirmar mejoras o degradaciones respecto a Qwen2.5-Coder-7B-Instruct.

## Limitaciones y advertencias

- Documentacion minima: la model card es la plantilla por defecto de Unsloth; no se describe el dataset, los hiperparametros ni el proposito del ajuste.
- Sin benchmarks: no hay evidencia publicada de que el ajuste mejore al modelo base; podria degradar capacidades si el dataset fue pequeno o sesgado.
- Riesgo de alucinacion: inherente a los modelos de 7B, especialmente en tareas de codigo con APIs poco comunes o en razonamiento multi-paso.
- Idioma: declarado solo en ingles; el rendimiento en castellano no esta garantizado.
- Contexto: no se documenta la longitud de contexto efectiva tras el ajuste; conviene asumir la del modelo base (32.768 tokens) con cautela.
- Licencia: Apache 2.0 permite uso comercial, pero al derivar de Qwen2.5-Coder conviene revisar tambien los terminos del modelo base y de la cuantizacion de Unsloth.
- Cuantizacion base: el ajuste se hizo sobre pesos bnb-4bit, lo que puede introducir perdida de calidad adicional frente a un ajuste en fp16.
- Adopcion nula: 0 descargas y 0 likes indican que el modelo no ha sido validado por la comunidad.
- Caveat de produccion: no se recomienda su uso en produccion sin evaluacion propia frente al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tejassony/foundry-1.5
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl

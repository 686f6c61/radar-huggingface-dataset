# ZLouada/GOTHAM-3B

## Resumen

GOTHAM-3B es un modelo de lenguaje conversacional de 3.085.938.688 parametros (~3,1B) desarrollado por Zakaria Louada (usuario ZLouada) a partir del modelo base Qwen/Qwen2.5-3B. El autor lo presenta como un asistente conversacional afinado mediante un proceso en dos etapas: Supervised Fine-Tuning (SFT, que el autor denomina "Stage 2") seguido de Direct Preference Optimization (DPO, "Stage 3"). El resultado es un modelo orientado a mantener conversaciones multi-turno con un estilo alineado a las preferencias del autor.

El modelo se distribuye principalmente en formato GGUF (libreria `gguf`), con un repositorio de 8,1 GB que incluye al menos una cuantizacion F16 y un Modelfile para su uso directo con Ollama. Esto lo situa como una opcion practica para despliegue local en hardware de consumo, aprovechando la arquitectura transformer decoder-only de Qwen2.5-3B, que ofrece una ventana de contexto nativa amplia (Qwen2.5-3B soporta hasta 32.768 tokens en su configuracion original, aunque el autor no documenta cambios en este aspecto).

La relevancia actual del modelo es limitada pero concreta: se trata de un ajuste fino comunitario de bajo perfil (184 descargas, 1 like en el momento de la consulta) pensado para experimentacion y uso conversacional local. No hay publicacion de benchmarks, licencia explicita ni documentacion detallada sobre el dataset de entrenamiento, lo que restringe su adopcion en entornos de produccion serios. Su interes radica en ser un ejemplo de pipeline SFT+DPO sobre una base solida como Qwen2.5-3B, empaquetado para Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-3B) |
| Parametros totales | 3.085.938.688 (~3,1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (base Qwen2.5-3B: 32.768 tokens) |
| Tipos de cuantizacion | F16 documentada; otras cuantizaciones GGUF no confirmadas |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo de 8,1 GB con `gotham-3b-f16.gguf` y `Modelfile`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-3B: un transformer decoder-only con atencion por causalidad, RoPE para codificacion posicional y las innovaciones propias de la familia Qwen2.5 (por ejemplo, atencion con QKV bias y normalizacion RMSNorm). El autor no documenta modificaciones estructurales sobre la base, por lo que se asume que la arquitectura es identica a la de Qwen2.5-3B.

El entrenamiento se describe en dos etapas: un Supervised Fine-Tuning (SFT) sobre datos conversacionales no especificados, seguido de Direct Preference Optimization (DPO) para alinear las respuestas a preferencias humanas. No se detalla el numero de tokens de entrenamiento, la composicion del dataset, la procedencia de los datos de preferencia ni si hubo filtrado o mitigacion de sesgos. Tampoco se menciona el uso de tecnicas como decodificacion especulativa, atencion lineal o mezcla de expertos. La ausencia de estos datos impide evaluar la calidad del ajuste o reproducir el pipeline.

## Capacidades

- Generacion de texto conversacional multi-turno, con estilo de asistente.
- Razonamiento basico y respuesta a preguntas generales, heredado de Qwen2.5-3B.
- Generacion de codigo y matematicas a nivel de modelo pequeno (capacidad no verificada mediante benchmarks).
- Soporte de tool calling / function calling: no documentado por el autor; la base Qwen2.5-3B lo soporta, pero el ajuste SFT+DPO podria haber alterado este comportamiento.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: no documentadas; la base Qwen2.5-3B es multilingue (incluye espanol, ingles, chino y otros), pero el ajuste podria haber reducido el soporte.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede desplegarse en Ollama con `ollama run hf.co/ZLouada/GOTHAM-3B:F16` para mantener conversaciones multi-turno en una maquina personal, gracias a su tamano de 3,1B que cabe en GPUs de consumo con cuantizacion adecuada.
- Prototipado rapido de chatbots: util para validar flujos conversacionales en fases tempranas de desarrollo, ya que el empaquetado GGUF y el Modelfile facilitan la integracion en pipelines de prueba sin infraestructura dedicada.
- Educacion y experimentacion con SFT+DPO: sirve como ejemplo practico de un pipeline de alineacion en dos etapas sobre Qwen2.5-3B, util para investigadores que quieran estudiar el efecto de DPO en modelos pequenos.
- Generacion de texto asistida en entornos offline: al ser un modelo local, puede usarse para redactar borradores, resumir textos o responder consultas sin conexion, en escenarios donde la privacidad impide enviar datos a APIs externas.
- Evaluacion comparativa de ajustes comunitarios: permite comparar el comportamiento de un ajuste SFT+DPO frente al Qwen2.5-3B original en tareas conversacionales, como parte de estudios de alineacion.
- Base para nuevos ajustes: al estar disponible en GGUF y derivar de Qwen2.5-3B, puede servir como punto de partida para fine-tunings adicionales (por ejemplo, LoRA) en dominios especificos, aunque la falta de licencia explicita es un caveat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en F16, aproximadamente 6,2 GB solo para pesos (3,1B x 2 bytes), mas overhead de contexto y KV cache; en cuantizaciones de 8 bits, ~3,5 GB; en 4 bits, ~2 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: para F16, una GPU con 8-10 GB de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 3070); para cuantizaciones 4-bit, GPUs con 4-6 GB (GTX 1650, RTX 3050).
- Cabe en GPU de consumo: si, en la mayoria de GPUs modernas con al menos 6 GB de VRAM si se usa cuantizacion; en F16 requiere 8 GB o mas.
- Opciones de despliegue: Ollama (soporte oficial via Modelfile y tag `:F16`), llama.cpp (formato GGUF), y potencialmente vLLM o TGI si se convierte a safetensors (no incluido en el repo).
- Latencia y throughput estimados: no disponibles; dependeran del hardware y la cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GOTHAM-3B | 3,1B | no disponible (base 32.768) | no disponible | GGUF en HF, Ollama | Ajuste SFT+DPO comunitario |
| Qwen2.5-3B | 3,1B | 32.768 tokens | Apache 2.0 (base) | safetensors, GGUF, amplia | Modelo base, benchmarks publicados |
| Llama 3.2 3B | 3,2B | 128.000 tokens | Llama 3.2 Community License | safetensors, GGUF, amplia | Multilingue, benchmarks publicados |
| Phi-3.5-mini | 3,8B | 128.000 tokens | MIT | safetensors, GGUF, amplia | Enfocado en razonamiento y codigo |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de Qwen2.5-3B y un ajuste SFT+DPO sin datos publicos, los sesgos del dataset de preferencia son desconocidos.
- Riesgo de alucinacion: inherente a modelos de 3B; sin benchmarks ni evaluacion, no se puede cuantificar.
- Limitaciones de contexto o idioma: la model card no especifica contexto ni idiomas; el ajuste podria haber reducido el soporte multilingue de la base.
- Restricciones de licencia para uso comercial: la licencia no esta disponible, lo que impide asumir permisos de uso comercial; se debe contactar con el autor antes de cualquier despliegue productivo.
- Caveats para produccion: ausencia de benchmarks, de documentacion de datos de entrenamiento y de versionado estable; el modelo tiene muy poca traccion (184 descargas, 1 like), lo que sugiere falta de validacion comunitaria.
- El repositorio solo incluye GGUF F16 y Modelfile; no hay safetensors ni otras cuantizaciones confirmadas, lo que limita su uso en frameworks que requieren pesos completos.

## Enlaces

- Hugging Face: https://huggingface.co/ZLouada/GOTHAM-3B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B
- Ollama (uso directo): `ollama run hf.co/ZLouada/GOTHAM-3B:F16`
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.

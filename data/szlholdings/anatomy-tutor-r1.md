# SZLHOLDINGS/anatomy-tutor-r1

## Resumen

`anatomy-tutor-r1` es un adaptador LoRA (formato PEFT) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.5-0.8B. Según los metadatos de la ficha de Hugging Face, el modelo padre es `Qwen/Qwen3.5-0.8B`, pero la propia model card muestra un ejemplo de carga que referencia `Qwen/Qwen3.5-9B`, una discrepancia que conviene verificar en `adapter_config.json` antes de usarlo.

El artefacto se presenta como un modelo interno del "estate" de SZL Holdings, orientado a tareas de tutoría de anatomía (tags `anatomy` y `szl-estate`), con licencia Apache 2.0 y pipeline de `text-generation`. El repositorio declara 0 descargas y un tamaño de 0.0 GB, coherente con un adaptador de pesos ligeros en lugar de un modelo completo. El aviso de la model card indica que se trata de un "artefacto entrenado del estate" con linaje interno.

Su relevancia práctica es limitada fuera del ecosistema del autor: no hay datos publicados de entrenamiento, benchmarks ni evaluación de calidad, y los ficheros del adaptador residen en la subcarpeta `final/`, por lo que una carga directa sobre la raíz del repositorio falla. Debe tratarse como un experimento interno reproducible más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only (base Qwen/Qwen3.5-0.8B; la model card cita Qwen/Qwen3.5-9B en el ejemplo de carga) |
| Parametros totales | No disponible para el adaptador; base declarada de 0.8B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos safetensors del adaptador; cuantizacion dependiente del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT, subcarpeta `final/`) |

## Arquitectura y entrenamiento

El repositorio contiene un adaptador LoRA gestionado con la librería `peft` sobre un modelo base de la familia Qwen3.5. La carga debe realizarse con `PeftModel.from_pretrained(base, "SZLHOLDINGS/anatomy-tutor-r1", subfolder="final")`, ya que los ficheros del adaptador no están en la raíz del repositorio. La auditoría interna del autor (LAP105, 2026-12-06) registra 11 ficheros en el repositorio y 1 fichero de pesos.

No se han publicado detalles sobre el dataset de entrenamiento, el número de tokens, la composición de los datos, el rango del adaptador, la tasa de aprendizaje ni si se empleó RLHF o DPO. Tampoco hay información sobre innovaciones técnicas como decodificación especulativa o atención lineal. La única indicación temática es el tag `anatomy`, que sugiere un ajuste orientado a contenido de anatomía.

## Capacidades

- Generación de texto en el dominio temático declarado (anatomía), heredada del modelo base Qwen3.5.
- Soporte multilingüe: no disponible (los idiomas no están declarados en la ficha).
- Tool calling / function calling: no disponible; no se documenta soporte explícito.
- Uso en agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo pensamiento, visión, audio): no disponible.
- Carga como adaptador PEFT sobre el modelo base mediante `subfolder="final"`.

## Casos de uso

- Tutoría de anatomía en entornos educativos internos: el adaptador se carga sobre el modelo base Qwen3.5-0.8B para responder preguntas de repaso de anatomía; es adecuado únicamente si se valida su calidad, dado que no hay benchmarks publicados.
- Prototipado de asistentes de estudio: al ser un adaptador LoRA ligero, permite experimentar con ajuste de dominio sin desplegar un modelo completo, siempre que se respete la ruta `final/` en la carga.
- Reproducción de linaje interno: el repositorio está pensado como artefacto auditable del estate de SZL Holdings, útil para trazabilidad y comparación entre versiones (`anatomy-tutor-r1`).
- Integración en pipelines PEFT: puede combinarse con el modelo base en scripts de `transformers` + `peft` para evaluar el efecto del ajuste frente al base sin adaptador.
- Evaluación comparativa de adaptadores: sirve como referencia para medir degradación o ganancia respecto al modelo base en tareas de anatomía dentro de un banco de pruebas propio.
- Demostraciones internas de generación de texto: el pipeline `text-generation` permite levantar una demo mínima con `transformers`, aunque no se recomienda para cargas de producción sin evaluación previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador; depende del modelo base (0.8B según los metadatos, 9B según el ejemplo de la model card).
- GPU recomendadas: no disponible; un modelo base de 0.8B cabe en GPU consumer (RTX 3060/4060 en fp16), pero la cifra de 9B citada en la card requeriría al menos 18-24 GB en fp16.
- GPU consumer: probablemente sí para el base de 0.8B; no confirmado para el 9B.
- Opciones de despliegue: `transformers` + `peft` (carga documentada); vLLM, llama.cpp, Ollama y TGI no están documentados para este adaptador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anatomy-tutor-r1 (adaptador sobre Qwen3.5-0.8B) | Adaptador LoRA; base 0.8B | No disponible | Sin benchmarks | Apache 2.0 | Público en HF, 0 descargas |
| Qwen/Qwen3.5-0.8B (base) | 0.8B | No disponible en esta ficha | No disponible | No disponible en esta ficha | Público en HF |
| Qwen/Qwen3.5-9B (citado en la card) | 9B | No disponible en esta ficha | No disponible | No disponible en esta ficha | Público en HF |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoría (adaptadores de tutoría de anatomía); se indica "no disponible".

## Limitaciones y advertencias

- Discrepancia entre el modelo base declarado en los metadatos (`Qwen/Qwen3.5-0.8B`) y el citado en el ejemplo de carga de la model card (`Qwen/Qwen3.5-9B`): verificar `adapter_config.json` antes de usar.
- Los ficheros del adaptador están en la subcarpeta `final/`; una carga desde la raíz del repositorio falla.
- Sin benchmarks ni evaluación publicada: no hay evidencia de calidad en tareas de anatomía ni de no regresión respecto al base.
- Sin información sobre datos de entrenamiento: riesgo de sesgos y de alucinación no cuantificado.
- Idiomas no declarados: no se garantiza soporte multilingüe.
- 0 descargas y tamaño de repositorio de 0.0 GB: artefacto interno sin validación externa.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación desaconseja su uso en producción sin pruebas propias.
- La model card incluye avisos de gobernanza interna del autor que no constituyen garantías técnicas.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/anatomy-tutor-r1
- Repositorio fuente: https://github.com/szl-holdings/anatomy
- Índice del estate: https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Organización en GitHub: https://github.com/szl-holdings

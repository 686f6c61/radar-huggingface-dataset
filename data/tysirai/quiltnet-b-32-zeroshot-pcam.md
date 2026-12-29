# tysirai/QuiltNet-B-32-ZeroShot-PCam

## Resumen

QuiltNet-B-32-ZeroShot-PCam es un modelo de clasificación de imágenes histopatológicas en modo zero-shot, publicado por TysirAI bajo el identificador `tysirai/QuiltNet-B-32-ZeroShot-PCam`. Se trata de una reconstrucción (rebuild) del modelo QuiltNet-B-32, un CLIP ViT-B/32 entrenado sobre el conjunto de datos Quilt-1M (un millón de pares imagen-texto de histopatología), adaptado aquí a un protocolo concreto de clasificación binaria/multiclase sobre la tarea PCam (detección de tejido tumoral metastásico en ganglios linfáticos).

El modelo clasifica una imagen de tejido histopatológico comparándola contra embeddings de texto precalculados para cada clase, sin necesidad de entrenamiento adicional en los datos del protocolo. La relevancia actual radica en que ofrece una interfaz reproducible y verificada (con métricas de fidelidad frente al modelo original dentro de 1.4e-06) para evaluación zero-shot en patología digital, un caso de uso donde los modelos de visión-lenguaje clínicos están ganando protagonismo.

Arquitectura CLIP ViT-B/32, licencia MIT para los pesos, formato safetensors y un tamaño de repositorio de 0.4 GB. El modelo está explícitamente marcado por sus autores como de solo investigación y no apto para diagnóstico clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-B/32 (vision-language contrastivo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo generativo de texto; entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (etiquetas de clase en inglés: "lymph node", "lymph node containing metastatic tumor tissue") |
| Licencia | MIT (pesos); Apache-2.0 (código); datos de entrenamiento: desconocida |
| Formato de pesos | safetensors (`model.safetensors` y `head.safetensors`) |

## Arquitectura y entrenamiento

El modelo se basa en QuiltNet-B-32, un CLIP con encoder visual ViT-B/32 entrenado por Ikezogwo et al. sobre Quilt-1M, un corpus de un millón de pares imagen-texto extraídos de histopatología. La arquitectura es la de un transformer de visión-contraste multimodal: un encoder de imagen y un encoder de texto entrenados con pérdida contrastiva, más una escala de logit aprendida.

En esta reconstrucción, el repositorio almacena el encoder de imagen, los embeddings de texto precalculados para cada clase y la escala de logit; el encoder de texto no se necesita en inferencia. La clasificación es zero-shot: cada patch se compara contra un embedding de texto por clase, construido promediando los embeddings de cuatro plantillas de prompt del paper (Table 10) rellenadas con los nombres de clase de `eval/en_classnames.json`. La entrada se redimensiona (bicúbica) y recorta centralmente a 224x224, normalizada con la media y desviación típica de CLIP.

## Capacidades

- Clasificación de imágenes histopatológicas en modo zero-shot (sin entrenamiento específico en los datos del protocolo).
- Clasificación multiclase binaria sobre PCam: ganglio linfático sin tumor frente a ganglio linfático con tejido tumoral metastásico.
- Extracción de logits, probabilidades y etiqueta predicha por imagen (`cls:logits`, `cls:probs`, `cls:label`).
- Inferencia batched: la salida `Tensor(B, C)` admite múltiples imágenes simultáneamente.
- No es un modelo generativo: no produce texto ni razonamiento.
- Sin soporte documentado de tool calling, agentes ni multi-step reasoning.
- Sin capacidades de visión general fuera del dominio histopatológico.

## Casos de uso

- Clasificación de patches de tejido en investigación de patología digital: el modelo puntúa cada patch contra embeddings de clase precalculados, adecuado para pipelines experimentales de detección de metástasis en ganglios linfáticos sin reentrenamiento.
- Evaluación comparativa de modelos de visión-lenguaje clínicos: dado que el repositorio documenta fidelidad frente al modelo original (atol 0.001 en logits, 0.0001 en probabilidades), sirve como referencia reproducible en estudios de benchmark zero-shot.
- Prototipado rápido de clasificadores histopatológicos: al no requerir encoder de texto en inferencia, permite desplegar un clasificador binario con coste de memoria reducido.
- Filtrado previo en pipelines de revisión de biopsias de ganglio linfático: en contextos de investigación, puede priorizar patches sospechosos antes de una revisión manual exhaustiva.
- Validación de prompts y etiquetas: permite probar plantillas de prompt alternativas y nombres de clase para estudiar su efecto en la clasificación zero-shot.
- Docencia y formación en vision-language aplicado a medicina: ejemplo reproducible de cómo un CLIP médico generaliza zero-shot a una tarea específica sin datos de la tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato cuantitativo documentado es la fidelidad frente al modelo original (`wisdomik/QuiltNet-B-32` en commit `8ce77289`, con su encoder de texto): las probabilidades coinciden dentro de 1.4e-06 en el conjunto de fidelidad; tolerancias `atol` 0.001 para `cls:logits` y 0.0001 para `cls:probs`.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el tamaño del repositorio es de 0.4 GB, por lo que la inferencia debería ocupar menos de 1 GB en FP32 y menos de 0.5 GB en FP16.
- GPU recomendadas: no disponible en la documentación; por tamaño, cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos ~1 GB de VRAM libre.
- Opciones de despliegue: el modelo usa la librería `tysirai` (carga mediante `tysirai.load("hf://tysirai/QuiltNet-B-32-ZeroShot-PCam@v2")`). Requiere una release de TysirAI posterior a v0.1.6 (las anteriores cargan v1). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| tysirai/QuiltNet-B-32-ZeroShot-PCam | CLIP ViT-B/32 (rebuild) | Imagen 224x224 | MIT (pesos) | Hugging Face |
| wisdomik/QuiltNet-B-32 | CLIP ViT-B/32 (original) | Imagen 224x224 | no disponible | Hugging Face |
| Otros modelos clínicos de visión-lenguaje | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo card de los autores originales indica que el modelo es solo para investigación y que cualquier uso desplegado queda fuera de alcance; no es apto para diagnóstico.
- Riesgo de alucinación: como clasificador zero-shot, puede asignar etiquetas con alta confianza a tejidos fuera de distribución; no hay calibración documentada para uso clínico.
- Dominio restringido: entrenado en histopatología (Quilt-1M) y evaluado en el protocolo PCam (ganglio linfático); no se garantiza generalización a otros tejidos u órganos.
- Idiomas: las etiquetas de clase y las plantillas de prompt están en inglés; el comportamiento en otros idiomas no está documentado.
- Licencia de datos de entrenamiento desconocida (`training_data: unknown`), lo que puede afectar a la trazabilidad para uso comercial.
- La licencia MIT aplica a los pesos, pero el código del proveedor es Apache-2.0 y el modelo original tiene su propia política de uso (solo investigación).
- Dependencia de la librería `tysirai` y de una versión mínima (posterior a v0.1.6); no hay integración documentada con frameworks estándar como transformers o vLLM.
- El repositorio no contiene copia de los pesos originales: la primera carga descarga los archivos desde Hugging Face, lo que introduce una dependencia de red y de disponibilidad del repositorio original.
- El ejemplo de la model card es software de muestra; su salida no constituye un diagnóstico.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/QuiltNet-B-32-ZeroShot-PCam
- Paper: https://arxiv.org/abs/2306.11207
- Código original: https://github.com/wisdomikezogwo/quilt1m
- Pesos originales: https://huggingface.co/wisdomik/QuiltNet-B-32
- Ejemplo de entrada: https://github.com/tysirai/examples/blob/samples-v1/samples/histo/lymph-node.png

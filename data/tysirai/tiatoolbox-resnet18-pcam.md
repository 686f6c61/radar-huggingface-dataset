# tysirai/TIAToolbox-ResNet18-PCam

## Resumen

TIAToolbox-ResNet18-PCam v3 es un modelo de clasificación de imágenes médicas publicado por TysirAI como reconstrucción ("rebuild") de la red ResNet18 entrenada originalmente por TIAToolbox para la detección de tejido metastásico en parches histológicos de ganglios linfáticos. El modelo trabaja sobre parches de 96 x 96 píxeles a 1,0 mpp (micrómetros por píxel) procedentes del conjunto PatchCamelyon (PCam), y devuelve una clasificación binaria entre las clases `no_tumor` y `tumor`.

La publicación no distribuye una copia de los pesos originales en el repositorio: la primera carga del modelo descarga el fichero `resnet18-pcam.pth` desde Hugging Face y genera un `model.safetensors` con el mismo SHA-256 que la versión anterior. La inferencia se realiza mediante la librería `tysirai` (versión 0.1.8 en la prueba publicada), con entrada `images` y salidas `cls:logits`, `cls:probs` y `cls:label`.

El modelo es relevante como referencia reproducible para pipelines de patología computacional y como ejemplo de integración de modelos clásicos de visión en infraestructuras modernas de carga de modelos. Su uso está restringido a investigación y no debe emplearse para diagnóstico clínico, tal y como advierte el propio autor.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet18 (CNN residual) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 96 x 96 píxeles RGB a 1,0 mpp) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante estándar de PyTorch) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC0-1.0 (pesos y datos de entrenamiento); Apache-2.0 (código) |
| Formato de pesos | `model.safetensors` generado a partir de `resnet18-pcam.pth` de TIACentre |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ResNet18, una red neuronal convolucional residual con conexiones de salto. Fue entrenada por TIAToolbox (Pocock et al., Communications Medicine, 2022) para la tarea de clasificación multiclase descrita en el pipeline como `medical/classification/multiclass`, aunque el conjunto PatchCamelyon emplea dos clases (`no_tumor` y `tumor`). Los datos de entrenamiento proceden de `tysirai/PatchCamelyon-Cls@v1`.

La versión v3 de este repositorio es una reconstrucción de la v2 sin la copia de los pesos: en la primera carga se descarga `resnet18-pcam.pth` del repositorio `TIACentre/TIAToolbox_pretrained_weights` (revisión `eb2f3115`) y se transforma en `model.safetensors` con el mismo SHA-256. El preprocesado sigue la configuración de TIAToolbox: escala del parche RGB a `[0, 1]` con `ToTensor` sin normalización adicional; los parches de otro tamaño se redimensionan con interpolación bilineal y se recortan al centro a 96 píxeles.

No se detalla en la información disponible el número de tokens, la composición completa del dataset, ni si se emplearon técnicas de RLHF o DPO, algo por otro lado poco habitual en un modelo de clasificación de imágenes.

## Capacidades

- Clasificación binaria de parches histológicos en dos clases: `no_tumor` y `tumor`.
- Procesamiento de imágenes RGB de 96 x 96 píxeles a 1,0 mpp con preprocesado específico (escalado bilineal + recorte central si la entrada es de otro tamaño).
- Salida en forma de logits (`cls:logits`), probabilidades (`cls:probs`) y etiqueta entera (`cls:label`).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es un modelo multilingüe: no procesa texto.
- No dispone de modo thinking, ni capacidades de visión generalista, audio u otras modalidades.

## Casos de uso

- Investigación en patología computacional: evaluar la precisión de una referencia ResNet18 sobre PatchCamelyon antes de entrenar modelos propios, dado que la fidelidad respecto al pipeline original se verifica con `atol` de 1e-4 en logits y 1e-5 en probabilidades.
- Reproducción de resultados de TIAToolbox: replicar experimentos publicados con el mismo preprocesado (escala a `[0, 1]` sin normalización) y los mismos pesos (`resnet18-pcam.pth` en revisión `eb2f3115`).
- Docencia y prototipado: ilustrar un pipeline completo de clasificación de imágenes médicas con la librería `tysirai`, desde la carga del modelo (`hf://tysirai/TIAToolbox-ResNet18-PCam@v3`) hasta la obtención de etiquetas.
- Generación de etiquetas preliminares sobre grandes conjuntos de parches PCam en un entorno de investigación, con fines de anotación asistida y posterior revisión por patólogo.
- Integración en pruebas de regresión: utilizar los valores de logits y probabilidades como referencia para verificar que nuevos entornos de inferencia (CPU/GPU) producen los mismos resultados con tolerancias de 1e-4 y 1e-5.
- Benchmark comparativo de CNN clásicas frente a modelos transformer de visión en la tarea de detección de metástasis en ganglio linfático, usando PCam como banco de pruebas común.
- Formación de modelos derivados: emplear las representaciones o los logits como línea base al ajustar (fine-tuning) redes sobre datasets histológicos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card incluye una ejecución de ejemplo con `tysirai 0.1.8` en CPU (2026-12-29) sobre `histo/lymph-node.png`, con logits `[[0.5154, -0.5084]]`, probabilidades `[[0.7357, 0.2643]]` y etiqueta `[0]`, correspondiente a `no_tumor`. El propio autor señala que esa salida es incorrecta para la imagen de muestra (un ganglio con metástasis) y advierte de que una única imagen no mide el rendimiento del modelo. También se publica una tabla de fidelidad:

| Salida | atol | rtol |
|---|---|---|
| `cls:logits` | 0.0001 | 0 |
| `cls:probs` | 1e-05 | 0 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repo es 0,0 GB y la model card no publica parámetros ni pesos.
- GPU recomendadas: no disponible. La ejecución verificada se realizó en CPU.
- Compatibilidad con GPU de consumo: no confirmada; al ser una ResNet18 de visión sobre parches de 96 x 96, es presumible que quepa en cualquier GPU de consumo, pero no hay datos oficiales.
- Opciones de despliegue: la librería `tysirai` (versión posterior a 0.1.6 para cargar v3; las versiones anteriores cargan v2). No se documenta soporte oficial de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: no disponibles. La única referencia es la ejecución en CPU ya citada, sin tiempos publicados.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tarea | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/TIAToolbox-ResNet18-PCam | ResNet18 | Clasificación binaria de parches PCam | 96 x 96 px a 1,0 mpp | CC0-1.0 (pesos) | Librería `tysirai`, carga vía `hf://` |
| TIACentre/TIAToolbox_pretrained_weights | ResNet18 | Clasificación de parches PCam | 96 x 96 px a 1,0 mpp | No disponible en la información | Pesos originales en Hugging Face |
| Otras arquitecturas sobre PatchCamelyon (p. ej. CNN o ViT de terceros) | no disponible | Clasificación binaria de parches PCam | no disponible | no disponible | no disponible en la información |

La comparativa con modelos alternativos no puede completarse con datos verificables; el propio autor indica que la fidelidad respecto al pipeline original es `0.0e+00` sobre el conjunto de fidelidad, lo que confirma que la diferencia con la referencia de TIAToolbox es nula en la práctica.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: la model card indica "Research use only; not for diagnosis". No debe emplearse en ningún flujo clínico ni para emitir diagnósticos.
- Salida incorrecta demostrada: en la ejecución de ejemplo publicada, el modelo clasifica como `no_tumor` una imagen de ganglio con metástasis, lo que evidencia que el rendimiento no puede asumirse a partir de un caso aislado.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplicable al ser un clasificador de imágenes, aunque sí existe riesgo de falsos negativos y falsos positivos en la clasificación.
- Restricciones de contexto o idioma: la entrada debe ser un parche histológico de 96 x 96 píxeles a 1,0 mpp; imágenes de otras características (otras modalidades, otras magnificaciones, textos) quedan fuera del dominio del modelo.
- Restricciones de licencia: los pesos se publican con CC0-1.0 y el código con Apache-2.0, pero TIAToolbox indica que los pesos siguen la licencia de sus datos de entrenamiento (enlace a la documentación de TIAToolbox en la model card); conviene revisar esa fuente antes de un uso comercial.
- Dependencia de la librería `tysirai`: el modelo requiere una versión posterior a 0.1.6; versiones anteriores cargan la v2. No se garantiza compatibilidad con otros formatos ni con `transformers`.
- Advertencia específica del autor: la model card pide editar `tysirai_card.yaml` en lugar del fichero generado, y marca el repositorio como reconstrucción, no como publicación original.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/TIAToolbox-ResNet18-PCam
- Paper de TIAToolbox: Pocock et al., "TIAToolbox as an end-to-end library for advanced tissue image analytics", Communications Medicine, 2022
- Código original: https://github.com/TissueImageAnalytics/tiatoolbox
- Pesos originales: https://huggingface.co/TIACentre/TIAToolbox_pretrained_weights/resolve/eb2f3115704b53c8d96de18963d93d5bfc9545e6/resnet18-pcam.pth
- Dato de entrenamiento: tysirai/PatchCamelyon-Cls@v1
- Documentación de licencias de pesos de TIAToolbox: https://tia-toolbox.readthedocs.io/en/latest/pretrained.html
- Ejemplo de entrada: https://raw.githubusercontent.com/tysirai/examples/samples-v1/samples/histo/lymph-node.png
- README del ejemplo: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md

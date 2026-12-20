# Xylolabs/Qwen3.5-0.8B-tt-model

## Resumen

Qwen3.5-0.8B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo base Qwen/Qwen3.5-0.8B como servicio de chat de texto con API compatible con OpenAI sobre un único chip Tenstorrent Blackhole. No se trata de un modelo entrenado desde cero, sino de un bundle de inferencia que incluye los pesos cuantizados en formato BFP4 (bloque de punto flotante de 4 bits) empaquetados para el acelerador Tensix.

El modelo subyacente es Qwen3.5-0.8B, un transformer de 0,8 mil millones de parámetros de la familia Qwen3.5 de Alibaba. La relevancia de esta ficha radica en que demuestra la viabilidad de servir modelos compactos en hardware no-GPU (aceleradores Tenstorrent) mediante el gestor `tt-model-manager`, con soporte para el catálogo y la caché de modelos de Tenstorrent.

El paquete está orientado a entornos x86-64 Linux con un chip Blackhole, requiere TT-NN 0.83.0 y SFPI 7.96.0, y se distribuye bajo licencia Apache-2.0 tanto para el código del bundle como para los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-0.8B); bundle de inferencia con cuantizacion BFP4 para Tenstorrent Tensix |
| Parametros totales | 0,8 mil millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bloque de punto flotante de 4 bits, formato `bfp4-packed`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo del bundle y pesos) |
| Formato de pesos | BFP4 empaquetado para Tenstorrent; revision fijada en `458ad0746280` |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B es un transformer denso de 0,8 mil millones de parámetros. La model card del bundle no documenta detalles del entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO), por lo que esos datos no están disponibles en la información proporcionada.

La contribución técnica de este paquete es la cuantización BFP4 y su empaquetado para el acelerador Tensix de Tenstorrent. El bundle se apoya en `tensix-runner` y `tensix-kernels` (repositorios de Xylolabs) para ejecutar la inferencia sobre un único chip Blackhole. El lanzador carga el tokenizador desde la misma revisión del checkpoint y realiza un calentamiento antes de anunciar disponibilidad. El despliegue se gestiona mediante `tt-model-manager`, que soporta el catálogo y la caché de modelos de Tenstorrent (`tt-model-cache`, `tt-model-catalog`, `tt-model-manager`).

## Capacidades

- Generación de texto en modo chat con API compatible con OpenAI.
- Servicio de inferencia text-only (no se menciona soporte multimodal).
- Ejecución sobre un único chip Tenstorrent Blackhole.
- Integración con el ecosistema `tt-model-manager` (`pull`, `serve`, `check`).
- Verificación de prompts mediante `tt-model check --no-tools`.
- Soporte de tool calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Servicio de chat local en hardware Tenstorrent: desplegar un endpoint compatible con OpenAI en un chip Blackhole mediante `tt-model serve`, útil en entornos donde no se dispone de GPU NVIDIA pero sí de aceleradores Tenstorrent.
- Prototipado de aplicaciones de texto en entornos de borde: el tamaño de 0,8B y la cuantización BFP4 permiten ejecutar el modelo en un único chip con bajo consumo, adecuado para demos y pruebas de concepto.
- Evaluación de la pila de software Tenstorrent: el bundle sirve como caso de referencia para validar TT-NN 0.83.0, SFPI 7.96.0 y `tt-model-manager` en un flujo de extremo a extremo.
- Integración en pipelines de CI/CD para pruebas de inferencia: el comando `tt-model check` permite verificar que el servicio responde correctamente tras el despliegue.
- Tareas de generación de texto de baja complejidad: resúmenes cortos, clasificación simple o generación de respuestas en aplicaciones internas donde la latencia y el coste importan más que la calidad máxima.
- Investigación sobre cuantización BFP4: el formato `bfp4-packed` y los kernels asociados permiten estudiar el impacto de la cuantización de 4 bits en modelos compactos sobre hardware Tensix.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Acelerador: un único chip Tenstorrent Blackhole (etiquetas `blackhole`, `p150`, `quietbox2`).
- Plataforma: x86-64 Linux.
- Software: TT-NN 0.83.0 y SFPI 7.96.0 (instalados por `install.sh`).
- VRAM estimada: no disponible (no es una GPU; se ejecuta sobre memoria del chip Blackhole).
- GPU recomendadas: no aplica; el bundle está diseñado para Tenstorrent Blackhole.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `tt-model-manager` (`tt-model pull`, `tt-model serve`, `tt-model check`), con `tensix-runner` y `tensix-kernels`.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-0.8B-tt-model | 0,8B | no disponible | Tenstorrent Blackhole | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | GPU/CPU generica | no disponible | Hugging Face |
| Xylolabs/Qwen3.5-0.8B-Tenstorrent-Tensix | 0,8B | no disponible | Tenstorrent Tensix | no disponible | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de datos de rendimiento ni de especificaciones de contexto para contrastar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- El bundle está restringido a hardware Tenstorrent Blackhole sobre x86-64 Linux; no es portable a GPU o CPU sin reelaboración.
- La cuantización BFP4 de 4 bits puede degradar la calidad respecto a los pesos originales en precisión completa; no se han publicado evaluaciones al respecto.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de idioma en la información proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero el aviso de marcas indica que es un proyecto comunitario independiente no afiliado a Tenstorrent Inc.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.
- Las revisiones de los repositorios auxiliares (`tensix-runner`, `tensix-kernels`) están fijadas a commits concretos; actualizarlas puede romper la compatibilidad.
- No se especifica la longitud de contexto soportada, dato crítico para planificar aplicaciones en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Pesos BFP4 empaquetados: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-Tenstorrent-Tensix/tree/458ad0746280eca0183922c0b2a88dca1f3a39e1/bfp4-packed
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/eabf478dc37db5707bebb437646cad58eba2d7b6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq

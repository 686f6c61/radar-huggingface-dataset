# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF es una cuantización en formato GGUF, realizada por el usuario Xylolabs, del modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview. El modelo cuenta con 422.234.747.987 parámetros totales y una nomenclatura que indica 24B parámetros activos, lo que apunta a una arquitectura de mezcla de expertos (MoE) con aproximadamente 422.000 millones de parámetros totales y unos 24.000 millones activos por token.

La variante "Uncensored" ha sido modificada mediante técnicas de "abliteration" para eliminar la capa de rechazo del modelo base y permitir la generación de contenido sin restricciones de seguridad, junto con una cuantización optimizada con matrices de importancia (imatrix) y formato MXFP4 para ejecución en llama.cpp. Esto la hace relevante para desarrolladores que necesitan modelos de gran escala sin restricciones de contenido y que quieren desplegarlos en hardware con VRAM limitada mediante cuantización.

El repositorio es de acceso restringido (gated), requiere aceptar condiciones en Hugging Face, y presenta un tamaño total de 1061,4 GB, lo que indica que incluye múltiples recuadres de cuantización de diferentes precisiones. La licencia es la Mistral 5 Ecosystem Open Weight License, con tag "other".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun la nomenclatura "422B-A24B" (inferida de los metadatos; no confirmada en la informacion proporcionada) |
| Parametros totales | 422.234.747.987 (~422,2 B) |
| Parametros activos | ~24 B (inferido de la nomenclatura "A24B"; no confirmado en la informacion proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con cuantizacion MXFP4 optimizada con imatrix; el repositorio de 1061,4 GB sugiere multiples niveles de cuantizacion, pero no se detallan cuales |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open Weight License (etiqueta: other) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es mistralai/NemoChonk-Flash-422B-A24B-Preview, del cual no se proporcionan detalles sobre arquitectura concreta, número de expertos, tokens de entrenamiento, composición del dataset ni si hubo fases de RLHF o DPO. La denominación "422B-A24B" indica un diseño MoE con 422.000 millones de parámetros totales y 24.000 millones activos por token, un patrón típico de los modelos de gran escala tipo Mixtral/Mistral. La variante GGUF ha sido cuantizada por Xylolabs con matrices de importancia (imatrix) en formato MXFP4, una cuantización de precisión reducida diseñada para reducir el espacio de memoria manteniendo la calidad de los pesos más relevantes.

La modificación "Uncensored" corresponde a una abliteration: una intervención sobre los pesos de atención y MLP que elimina direcciones de rechazo aprendidas durante el ajuste de alineamiento. No se detallan los métodos exactos, el dataset de evaluación ni las métricas de degradación asociadas a esta modificación, por lo que no es posible cuantificar el impacto en calidad frente al modelo base.

## Capacidades

- Generacion de texto conversacional en un pipeline de text-generation, segun la informacion del modelo.
- Generacion de codigo y razonamiento: no confirmado explicitamente, pero esperable en un modelo de la familia Mistral de 422B.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; no se listan idiomas soportados.
- Modo "sin censura" (abliterated): el modelo se presenta como uncensored, pensado para respuestas sin filtros de rechazo.
- Modo thinking: no confirmado.

## Casos de uso

- Generacion de contenido creativo sin restricciones: el modelo se presenta como uncensored y abliterated, por lo que es adecuado para escenarios editoriales, de ficcion o de escritura divulgativa donde el filtro de rechazo del modelo base resulta demasiado restrictivo.
- Investigacion sobre alineamiento y seguridad: descargar tanto el modelo base como la variante abliterated permite medir el efecto de la eliminacion de direcciones de rechazo en benchmarks de toxicidad, utilidad y seguridad.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye multiples recuadres GGUF (1061,4 GB totales) para comparar calidad entre niveles de cuantizacion en una misma maquina.
- Despliegue en servidores con VRAM limitada: al ofrecerse en GGUF con MXFP4 e imatrix, permite ejecutar un MoE de 422B en hardware modesto mediante llama.cpp, descargando por expertos en lugar de mantener todos los pesos activos en memoria.
- Fine-tuning o destilado posterior: la cuantizacion y la base MoE permiten usar el modelo como referencia para generar datos sinteticos o para destilar capacidades hacia modelos mas pequenos.
- Integracion en pipelines de generacion de codigo y documentacion tecnica: un modelo 422B-A24B destaca por razonamiento y generacion de texto largo, aunque se requiere validar su comportamiento por no estar disponibles los datos de benchmarks.
- Aplicaciones de conversacion multi-turno: el tag "conversational" y el pipeline text-generation indican soporte para dialogos, aunque no se conoce la ventana de contexto real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; depende del nivel de cuantizacion seleccionado y de si el runtime descarga o no todos los expertos. El repositorio ocupa 1061,4 GB en total con varias cuantizaciones.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamaño total del modelo, su explotación completa requiere soluciones multimodelo con memoria offload (CPU+RAM) o GPUs de centro de datos tipo A100/H100 para los recuadres mas grandes.
- Cabe en GPU de consumo: las cuantizaciones MXFP4 reducen el tamaño, pero un MoE de 422B no cabe completo en una RTX 4090. Es viable con llama.cpp usando mmap/offload a RAM y disco, siempre que haya RAM suficiente.
- Opciones de despliegue: llama.cpp (formato GGUF, con soporte MXFP4 e imatrix) es la via principal. Ollama, vLLM o TGI no estan mencionados en la informacion; el tag endpoints_compatible sugiere compatibilidad con Inference Endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF | ~422B totales / ~24B activos | No disponible | Mistral 5 Ecosystem Open Weight License | GGUF | Gated en HF |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | ~422B totales / ~24B activos | No disponible | Mistral 5 Ecosystem Open Weight License | Pesos originales | Base no gated (no confirmado) |
| Otros modelos MoE de gran escala del ecosistema Mistral | No disponible | No disponible | Variable | Variable | No disponible |

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoria. La comparativa mas directa y significativa es con su propio modelo base (sin la modificacion uncensored).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la informacion no incluye estudios de sesgo, pero el proceso de abliteration puede alterar la distribucion de respuestas en temas sensibles.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; los modelos MoE de este tamaño suelen mantener buenos resultados en instrucciones, pero sin benchmarks publicados no es posible cuantificarlo.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles; no se debe asumir soporte para espanol o idiomas minoritarios sin verificar.
- Restricciones de licencia: la Mistral 5 Ecosystem Open Weight License puede incluir condiciones especificas para uso comercial, redistribucion y despliegue; es necesario revisar el texto legal completo antes de utilizarlo en produccion.
- Acceso: el repositorio es gated y requiere aceptar condiciones en Hugging Face; las descargas automaticas en CI/CD fallaran sin un token adecuado y la aceptacion previa de la licencia.
- La variante uncensored puede producir contenido inapropiado o afirmaciones peligrosas; requiere filtros y salvaguardas propios en aplicaciones de cara al usuario.
- La abliteration no garantiza la eliminacion total del rechazo ni asegura que no aparezcan respuestas dañinas en otros dominios, y no se han publicado evaluaciones de calidad tras el proceso.
- La cuantizacion MXFP4 introduce degradacion frente a los pesos originales; no se han publicado metricas de la perdida de calidad por cuantizacion.
- El tamaño total del repositorio (1061,4 GB) exige capacidad de almacenamiento considerable para la descarga completa; es posible descargar solo los archivos de la cuantizacion deseada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Proyecto llama.cpp: no incluido en la informacion proporcionada
- Papers, blogs, repositorios y demos: no disponible en la informacion proporcionada

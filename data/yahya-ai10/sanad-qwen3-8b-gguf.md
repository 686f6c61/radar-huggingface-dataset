# yahya-ai10/sanad-qwen3-8b-GGUF

## Resumen

Sanad 8B GGUF es la distribucion cuantizada en formato GGUF (Q4_K_M) de Sanad 8B, un modelo especializado en verificacion de rumores en arabe para el contexto de Arabia Saudi. Lo desarrolla el usuario yahya-ai10 y deriva del ajuste fino `yahya-ai10/sanad-qwen3-8b-sft`, a su vez construido sobre Qwen3-8B. El repositorio ocupa 5,0 GB y los metadatos del Hub indican 8.190.735.360 parametros totales.

El modelo resuelve una tarea concreta: comprobar afirmaciones y rumores en arabe y emitir un veredicto acompanado de la fuente enlazada. Al estar empaquetado en GGUF, puede ejecutarse directamente con Ollama o con llama.cpp sin infraestructura adicional, lo que facilita su integracion en aplicaciones de verificacion de desinformacion en arabe.

Es relevante porque combina un modelo base open source de 8B (Qwen3-8B, Apache 2.0) con un ajuste orientado a fact-checking en arabe, un nicho con pocas alternativas publicadas, y ofrece una version lista para ejecutar en memoria de entorno de consumo. La licencia declarada es "other", heredada del modelo SFT, y no hay fichero LICENSE separado en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (según model card, derivado de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | arabe (ar), ingles (en) |
| Licencia | other (mismos terminos que yahya-ai10/sanad-qwen3-8b-sft) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni los datos de entrenamiento: remite al modelo base `yahya-ai10/sanad-qwen3-8b-sft` para resultado, detalles de entrenamiento y limites. Los metadatos indican que la relacion con ese modelo base es de cuantizacion. El modelo raiz ultimo es Qwen3-8B, de Qwen, con licencia Apache 2.0.

No se han publicado en la informacion disponible datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF, DPO ni innovaciones tecnicas concretas. Tampoco se documenta si el ajuste SFT empleo datos de verificacion en arabe de Arabia Saudi, aunque la etiqueta fact-checking y la descripcion "arabe rumor checker for Saudi Arabia" lo sugieren. El repositorio GGUF no incluye datos de entrenamiento.

## Capacidades

- Verificacion de rumores y afirmaciones en arabe, con emision de un veredicto por parte del modelo.
- Enlace a la fuente que respalda el veredicto, segun la model card ("always open the linked source").
- Conversacion multi-turno: el tag `conversational` figura en los metadatos del Hub.
- Multilingue limitado a arabe e ingles.
- Modo de pensamiento configurable: la model card indica desactivar las etiquetas think (`"think": false` en Ollama), tal como se hizo durante el entrenamiento.
- Ejecucion mediante Ollama y, por el formato, compatibilidad con otras herramientas que consumen GGUF.

No se documentan capacidades de vision, audio, tool calling ni uso como agente en la informacion disponible.

## Casos de uso

- Verificacion de desinformacion en redes sociales: el modelo recibe una afirmacion en arabe y devuelve un veredicto con fuente enlazada; es adecuado porque su tarea principal es el fact-checking en ese idioma.
- Moderacion de contenido en foros y plataformas arabe-hablantes: se usa como filtro previo para marcar publicaciones con posible rumor, de forma que un revisor humano confirme despues.
- Integracion en aplicaciones moviles o locales de verificacion: al ser un GGUF Q4_K_M de 5,0 GB y unos 16 GB de memoria, puede desplegarse en equipos de consumo sin GPU de datacenter.
- Redaccion de notas de verificacion periodistica en arabe: el modelo genera el veredicto y la referencia, que el periodista contrasta antes de publicar.
- Soporte en ingles para textos sobre Arabia Saudi: el doble idioma ar/en permite analizar afirmaciones redactadas en ingles sobre asuntos saudies.
- Base de comparacion en investigacion: sirve como linea base reproducible en estudios de verificacion de rumores en arabe, cuantificado en Q4_K_M para comparativas de coste y calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la pagina de `yahya-ai10/sanad-qwen3-8b-sft` para resultados.

## Requisitos de hardware

- Memoria estimada: unos 16 GB de RAM, segun indica la model card.
- Tamaño del fichero: el repositorio completo ocupa 5,0 GB (cuantizacion Q4_K_M).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no se especifica; con 5,0 GB de pesos en Q4_K_M es plausible en GPUs de 8-16 GB, pero no hay confirmacion del autor.
- Despliegue: Ollama, mediante `ollama pull hf.co/yahya-ai10/sanad-qwen3-8b-GGUF:Q4_K_M`; llama.cpp u otras herramientas compatibles con GGUF; integracion en la aplicacion Sanad App.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| sanad-qwen3-8b-GGUF (este) | 8,19B | no disponible | other | GGUF (Q4_K_M) | Fact-checking arabe, base Qwen3-8B |
| yahya-ai10/sanad-qwen3-8b-sft | no disponible | no disponible | other | no disponible | Modelo raiz sin cuantizar; mismos terminos |
| Qwen3-8B | no disponible en la informacion | no disponible | Apache 2.0 | no disponible | Modelo base original, generalista |
| Modelos especificos de fact-checking en arabe | no disponible | no disponible | no disponible | no disponible | No se identifican alternativas comparables en la informacion disponible |

## Limitaciones y advertencias

- Los veredictos son "una ayuda, no una prueba": la model card recomienda abrir siempre la fuente enlazada antes de dar por buena la conclusion.
- Riesgo de alucinacion: no hay datos sobre tasa de falsos positivos o negativos en la informacion proporcionada.
- Cobertura linguistica limitada a arabe e ingles; no se declara soporte para otras lenguas.
- Contexto maximo desconocido: no se indica la longitud de ventana en los metadatos ni en la model card.
- Uso comercial: la licencia es "other" y hereda los terminos del modelo SFT; no hay fichero LICENSE separado, por lo que las condiciones exactas deben consultarse en la pagina del modelo base. Se indica que Qwen3-8B es Apache 2.0, pero el ajuste SFT no hereda necesariamente esa licencia.
- Es necesario desactivar el modo de pensamiento en Ollama (`"think": false`) para reproducir el comportamiento de entrenamiento; no hacerlo puede producir salidas distintas de las esperadas.
- No se incluye dato de sesgos conocidos ni de evaluacion en dominios ajenos a Arabia Saudi.
- El repositorio no contiene datos de entrenamiento, lo que dificulta auditar el origen de las respuestas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/yahya-ai10/sanad-qwen3-8b-GGUF
- Modelo SFT base: https://huggingface.co/yahya-ai10/sanad-qwen3-8b-sft
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Aplicacion Sanad App: https://github.com/yzdvai/Sanad-App
- Ollama: https://ollama.com

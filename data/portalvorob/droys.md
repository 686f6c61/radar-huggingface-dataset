# Portalvorob/droys

## Resumen

`Portalvorob/droys` es un repositorio de modelo de generación de texto alojado en Hugging Face, creado el 24 de diciembre de 2026 por el autor Portalvorob. Se trata de un proyecto en estado embrionario: el propio autor lo etiqueta como "work-in-progress" y advierte en la model card que los pesos no están publicados y que, por tanto, el modelo no puede utilizarse todavía para inferencia.

La información disponible se limita a metadatos del repositorio y a un plan de trabajo por casillas (repositorio creado, tarjeta y configuración iniciales añadidos; pendientes la preparación del dataset, el entrenamiento, la evaluación y la publicación de pesos). No hay datos sobre arquitectura, tamaño, ventana de contexto ni capacitados concretas.

Su relevancia actual es meramente documental: sirve como registro del inicio de un proyecto bilingüe ruso-inglés, pero no es evaluable ni desplegable hasta que se publiquen los artefactos del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (config.json incluido como marcador de posicion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (sin pesos publicados) |
| Idiomas soportados | ruso (ru) e ingles (en) |
| Licencia | other (condiciones no concretadas; el autor indica que la licencia se especificara al publicar los pesos) |
| Formato de pesos | no disponible (no hay archivos de pesos en el repositorio) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo. El repositorio contiene un `config.json` que el propio autor califica como marcador de posicion ("заглушка"), por lo que no aporta datos fiables sobre tipo de red, dimensiones, cabezas de atención ni contexto máximo.

En cuanto al entrenamiento, el plan de trabajo lista como tareas pendientes la preparación del dataset, el entrenamiento propiamente dicho y la evaluación de calidad. No hay información sobre número de tokens, composición del corpus, uso de técnicas de alineación (RLHF, DPO) ni innovaciones técnicas. Tampoco consta si el modelo empleará transformers estándar, MoE, SSM u otra variante; la etiqueta `transformers` del repositorio es solo la librería declarada.

## Capacidades

- Generación de texto: es la tarea declarada en la pipeline (`text-generation`), aunque no hay evidencia empírica porque no existen pesos.
- Multilingüismo: declarado para ruso e inglés únicamente.
- Razonamiento, código, matemáticas, visión, audio o tool calling: no disponibles; la model card indica que la descripción de usos previstos se publicará tras los primeros experimentos.
- Capacidad de agentes y razonamiento multi-paso: no disponible.
- Modo de pensamiento u otras capacidades especiales: no disponible.

## Casos de uso

No hay casos de uso realizables con el estado actual del repositorio: al no existir pesos, el modelo no puede invocarse ni mediante Hugging Face Inference Endpoints ni con la librería `transformers`. Los escenarios siguientes son solo hipotéticos y dependen de que el proyecto avance:

- Generación de texto en ruso e inglés: una vez entrenado, el modelo podría emplearse en tareas de completado y redacción genérica, coherente con el pipeline declarado.
- Prototipado experimental en investigación: serviría como base para experimentos comparativos frente a modelos rusos ya consolidados en el momento de su publicación.
- Integración en pipelines de `transformers`: el repositorio declara compatibilidad con la librería de Hugging Face y la etiqueta `endpoints_compatible`, lo que permitiría despliegue gestionado cuando hubiera artefactos.
- Fine-tuning posterior: sería candidato para ajuste específico por dominios una vez se publique la licencia definitiva.
- Participación comunitaria: al ser un proyecto abierto en construcción, puede funcionar como caso de estudio de flujos de trabajo de publicación de modelos.
- Evaluación comparativa frente a alternativas rusas: útil como referencia de línea base en estudios de modelos multilingües, siempre que se complete el entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye "Evaluación de calidad" como tarea pendiente en su lista de estado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay parámetros publicados que permitan estimarla).
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: indeterminada, al no existir tamaño del modelo ni pesos.
- Opciones de despliegue: no aplicables por ahora; el repositorio no contiene archivos GGUF, safetensors ni ningún otro formato de pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se pueden identificar alternativas comparables sin conocer el tamaño, la arquitectura y el rendimiento del modelo. La única característica diferencial visible es su orientación bilingüe ru/en, que comparte con otros modelos del ecosistema, pero sin datos de parámetros ni evaluación la comparación carecería de sentido.

| Aspecto | droys | Alternativas comparables |
|---|---|---|
| Parametros | no disponible | no disponible |
| Contexto | no disponible | no disponible |
| Rendimiento | no disponible | no disponible |
| Licencia | other (por concretar) | no disponible |
| Pesos publicados | no | no disponible |

## Limitaciones y advertencias

- **No utilizable todavía**: los pesos no están publicados; el propio autor indica que el modelo no puede usarse para inferencia.
- **Documentación mínima**: la model card contiene el plan de trabajo pero ninguna especificación técnica real; `config.json` es un marcador de posicion.
- **Licencia sin concretar**: figura como `other` y la model card añade que la licencia se indicará al publicar los pesos, por lo que no se puede asumir permiso de uso comercial.
- **Idiomas restringidos**: únicamente están declarados ruso e inglés.
- **Sin evaluación**: no existen benchmarks, ni reportes de sesgos, alucinación u otros riesgos conocidos.
- **Riesgo de dependencia**: cualquier plan de progreso presentado por el autor no garantiza que las tareas pendientes vayan a completarse.
- **Advertencia general**: no es adecuado para producción en su estado actual bajo ningún escenario.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Portalvorob/droys
- Perfil del autor: https://huggingface.co/Portalvorob
- Otros enlaces (paper, blog, demo, código): no disponibles en la información proporcionada.

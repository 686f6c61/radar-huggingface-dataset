# yyuanuw/PEAR-LIBERO-objrel-L48-SplusF-s1234r-epoch3

## Resumen

PEAR-LIBERO-objrel-L48-SplusF-s1234r-epoch3 es un checkpoint de investigación publicado en Hugging Face por el usuario yyuanuw, exportado desde la ejecución `objrelL48_s1234r` en su época 3. Se trata de una política PEAR (policy) ajustada con pérdidas de predicción de observación y rejection sampling, orientada a tareas de manipulación robótica del benchmark LIBERO, y debe evaluarse con el arnés PEAR a bajo esfuerzo de razonamiento sobre LIBERO-Plus/PRO (configuración ext3500_p3k).

El repositorio contiene únicamente los pesos (sin estado del optimizador), con un total de 27.356.728.560 parámetros y un tamaño aproximado de 54,7 GB en formato safetensors. La etiqueta de arquitectura del Hub es `qwen3_5`, lo que sugiere que el checkpoint se construye sobre una base de la familia Qwen 3.5, aunque la model card no detalla la arquitectura interna ni el proceso de entrenamiento.

Su relevancia es limitada fuera del contexto de investigación: no hay descargas ni likes, no se declara licencia ni idiomas, y la información pública disponible se reduce a metadatos del Hub y a una model card muy breve. Es, por tanto, un artefacto experimental para reproducir o continuar experimentos de políticas robóticas, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta del Hub: `qwen3_5`) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card indica que se trata de una política PEAR para LIBERO, ajustada con pérdidas de predicción de observación (*observation-prediction losses*) y *rejection sampling*. El nombre del run (`objrelL48_s1234r`) sugiere una variante centrada en relaciones entre objetos (`objrel`), con una configuración `L48` y semilla o identificador `s1234r`, pero no se documenta el significado exacto de estos identificadores.

El checkpoint corresponde a la época 3 de entrenamiento y se exporta solo con pesos, sin estado del optimizador. No se especifican el número de tokens o episodios de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. La evaluación prevista es mediante el arnés PEAR a bajo esfuerzo de razonamiento sobre LIBERO-Plus/PRO (ext3500_p3k), lo que indica que el modelo está pensado para entornos de evaluación robótica y no para conversación general.

## Capacidades

- Política de manipulación robótica orientada al benchmark LIBERO (LIBERO-Plus/PRO).
- Ajuste con pérdidas de predicción de observación y rejection sampling, según la model card.
- Evaluación prevista con el arnés PEAR a bajo esfuerzo de razonamiento.
- No se documentan capacidades de generación de texto general, razonamiento, código, matemáticas, visión, tool calling, agentes o multilingüismo.
- No se documenta ningún modo especial (thinking, visión, audio) más allá de la referencia al bajo esfuerzo de razonamiento en la evaluación.

## Casos de uso

- Evaluación de investigación en LIBERO-Plus/PRO: el checkpoint está diseñado para ejecutarse con el arnés PEAR en la configuración ext3500_p3k, de modo que permite reproducir o comparar resultados de la política en tareas de manipulación.
- Estudio de pérdidas de predicción de observación: al ser un checkpoint de una política entrenada con esas pérdidas, sirve para analizar cómo afectan al comportamiento en tareas LIBERO frente a variantes sin ellas.
- Experimentos de rejection sampling: el run incorpora rejection sampling, por lo que el checkpoint es útil para estudiar el efecto de esta técnica en la calidad de las políticas resultantes.
- Comparación entre épocas: al tratarse de la época 3 de un run identificado (`objrelL48_s1234r`), permite comparar su rendimiento con otras épocas del mismo run si están disponibles.
- Punto de partida para fine-tuning posterior: los pesos exportados (sin optimizador) pueden servir como inicialización para nuevos ajustes en tareas LIBERO relacionadas.
- Reproducción de experimentos: el identificador del run y la configuración de evaluación permiten reconstruir el protocolo experimental en un entorno de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con 27.356.728.560 parámetros, en precisión completa (FP32) los pesos ocuparían aproximadamente 109 GB; en BF16/FP16, unos 54,7 GB, coherente con el tamaño del repositorio.
- GPU recomendadas: no disponible. Por tamaño de pesos en BF16, se requerirían GPUs con al menos 80 GB de VRAM (por ejemplo, A100 80 GB o H100) para cargar el modelo completo sin cuantización.
- ¿Cabe en GPU de consumo? No con los pesos completos en BF16; sería necesario cuantizar, y no se documentan tipos de cuantización soportados.
- Opciones de despliegue: no disponibles. La model card solo menciona el arnés PEAR para evaluación.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (políticas robóticas para LIBERO) ni datos de rendimiento que permitan establecer una comparación.

## Limitaciones y advertencias

- Checkpoint de investigación: la model card lo describe explícitamente como *research checkpoint*, no como modelo listo para producción.
- Sin licencia declarada: no se especifica licencia, por lo que el uso comercial y la redistribución quedan sin marco legal claro.
- Sin idiomas declarados: no hay información sobre soporte multilingüe ni sobre capacidades de texto general.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no evaluado en la información disponible; al ser una política robótica, el riesgo relevante es el fallo en la ejecución de tareas, no la alucinación textual.
- Limitaciones de contexto: no se documenta la longitud de contexto.
- Evaluación restringida: la model card indica evaluar con el arnés PEAR a bajo esfuerzo de razonamiento sobre LIBERO-Plus/PRO (ext3500_p3k); usar otra configuración puede invalidar la comparación.
- Sin estado del optimizador: el repositorio contiene solo pesos, por lo que no es posible reanudar el entrenamiento tal cual.
- Metadatos incompletos: no hay pipeline, descargas ni likes, y la model card es muy breve; muchos detalles técnicos quedan sin documentar.

## Enlaces

- Hugging Face: https://huggingface.co/yyuanuw/PEAR-LIBERO-objrel-L48-SplusF-s1234r-epoch3

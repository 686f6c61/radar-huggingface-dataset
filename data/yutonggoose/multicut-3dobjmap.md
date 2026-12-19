# YutongGoose/multicut-3dobjmap

## Resumen

IDFormer es un checkpoint publicado por YutongGoose que implementa el modelo descrito en el trabajo "Learning Affinities, Optimizing Identities: Minimum Cost Multicut for 3D Object Mapping". Se trata de un transformer que opera sobre todas las máscaras de instancia 2D de una misma categoría extraídas de un vídeo y predice, para cada par de máscaras, si corresponden al mismo objeto físico. Esas afinidades par a par se convierten después en identidades de objeto consistentes mediante un problema de multicut de coste mínimo.

El checkpoint incluido en el repositorio (`idformer.pt`, 0,4 GB) corresponde a la variante que utiliza únicamente geometría, sin características de apariencia DINOv2, y fue entrenada durante 30 000 pasos sobre datos de Infinigen, Hypersim, ScanNet y ScanNet++. Es relevante porque aborda la asociación de instancias a lo largo del tiempo en mapeo 3D, un paso crítico para construir mapas de objetos estables a partir de segmentaciones 2D ruidosas y no requiere un pipeline de features visuales adicional.

El modelo no es un modelo de lenguaje: no genera texto ni dispone de ventana de contexto en tokens, y su licencia es MIT tanto para pesos como para código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer sobre máscaras de instancia 2D (IDFormer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; opera sobre el conjunto de máscaras de un vídeo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no lingüístico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`idformer.pt`, estado del modelo más `cfg` y `step`) |

## Arquitectura y entrenamiento

IDFormer es un transformer que recibe como entrada todas las máscaras de instancia 2D de una categoría en un vídeo y produce afinidades par a par entre máscaras. Sobre esas afinidades se resuelve un problema de multicut de coste mínimo que agrupa las máscaras en identidades de objeto coherentes. El fichero de pesos contiene el diccionario de estado (`model`), la configuración de arquitectura (`cfg`, con las claves `nodes`, `model` y `backbone`) y el número de paso (`step`).

La variante publicada en este repositorio emplea solo geometría, sin características de apariencia DINOv2, y se entrenó durante 30 000 pasos con datos de Infinigen, Hypersim, ScanNet y ScanNet++. La model card no detalla el número de tokens, la composición exacta del dataset ni si se aplicaron técnicas de ajuste por preferencias; esos datos figuran como no disponibles.

## Capacidades

- Predicción de afinidades par a par entre máscaras de instancia 2D de una misma categoría en un vídeo.
- Asociación de instancias a lo largo del tiempo mediante multicut de coste mínimo para obtener identidades de objeto consistentes.
- Operación sobre representaciones geométricas, sin depender de features de apariencia.
- Integración en pipelines de mapeo 3D de objetos a partir de segmentaciones 2D.
- No dispone de generación de texto, razonamiento lingüístico, tool calling, capacidades de agente ni soporte multilingüe.

## Casos de uso

- Mapeo 3D de objetos en interiores: a partir de máscaras 2D por fotograma generadas por un segmentador, IDFormer agrupa las detecciones de una misma categoría y el multicut produce identidades estables que se pueden proyectar a una reconstrucción 3D.
- Reconstrucción de escenas con ScanNet o ScanNet++: el checkpoint está entrenado con esos datasets, por lo que encaja directamente en flujos de evaluación sobre esas colecciones.
- Segmentación de vídeo con identidad persistente: las afinidades par a par permiten mantener la misma etiqueta de objeto entre fotogramas sin un tracker heurístico adicional.
- Robótica de manipulación en entornos conocidos: la asociación de instancias facilita mantener referencias de objetos concretos mientras la cámara se mueve.
- Anotación semiautomática de datasets 3D: el modelo propone agrupaciones de máscaras que un anotador puede revisar, reduciendo el coste de etiquetado de identidades.
- Investigación en asociación de instancias: sirve como línea base reproducible para comparar métodos de clustering sobre afinidades aprendidas frente a enfoques clásicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el checkpoint ocupa 0,4 GB en disco, pero el consumo en memoria depende del número de máscaras por vídeo y de la configuración `cfg`.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el repositorio de código indica que `scripts/download_weights.sh` descarga los pesos a `weights/idformer.pt`; el despliegue se realiza ejecutando el código de inferencia del proyecto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye referencias a modelos comparables de asociación de instancias 3D ni resultados numéricos que permitan una comparación.

## Limitaciones y advertencias

- El checkpoint publicado emplea solo geometría y prescinde de características de apariencia DINOv2, lo que puede reducir la robustez en escenas con geometría ambigua.
- El entrenamiento se limita a Infinigen, Hypersim, ScanNet y ScanNet++ (30 000 pasos); el comportamiento fuera de esas distribuciones no está documentado.
- No hay resultados de benchmarks publicados, por lo que no es posible verificar el rendimiento cuantitativo.
- El paper está pendiente de enlace ("link coming"), de modo que los detalles metodológicos completos no están disponibles.
- La licencia MIT permite uso comercial, pero no se especifican restricciones adicionales sobre los datasets de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/YutongGoose/multicut-3dobjmap
- Project page: https://multicut-3dobjmap.github.io/
- Código: https://github.com/ChenYutongTHU/3D-Object-Mapping-via-Minimum-Cost-Multicut

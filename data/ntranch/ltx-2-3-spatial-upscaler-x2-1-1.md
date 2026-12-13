# NTRanch/ltx-2.3-spatial-upscaler-x2-1.1

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un espejo (mirror) de un único fichero de pesos perteneciente al modelo de difusión de vídeo LTX-2.3 de Lightricks. Concretamente, aloja `ltx-2.3-spatial-upscaler-x2-1.1.safetensors`, un componente de escalado espacial x2 de 995.743.560 bytes (aproximadamente 1 GB) que forma parte del pipeline de generación y mejora de vídeo de LTX-2.3. El repositorio lo publica el usuario NTRanch, que declara explícitamente no ser el autor del modelo y haber copiado el fichero sin modificaciones desde el release oficial de Lightricks el 13 de diciembre de 2026.

El interés de esta ficha es limitado desde el punto de vista de la evaluación de modelos: no hay parámetros de lenguaje, ni tokenizador, ni arquitectura transformer descrita, ni datos de entrenamiento publicados en la información disponible. Se trata de un artefacto auxiliar dentro de un sistema mayor de generación de vídeo, y su relevancia práctica depende enteramente de LTX-2.3. La licencia aplicable es la LTX-2 Community License Agreement, que incluye restricciones de uso aceptable recogidas en el anexo A del acuerdo.

La información disponible no permite caracterizar el modelo subyacente más allá de su función (escalado espacial x2), su tamaño en disco y su procedencia. Cualquier dato sobre arquitectura interna, contexto, cuantización o rendimiento debe considerarse no disponible en esta fuente y remitirse al repositorio upstream de Lightricks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (componente de escalado espacial x2 del pipeline LTX-2.3) |
| Parametros totales | no disponible (fichero de 995.743.560 bytes, ~1 GB) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente precision original) |
| Idiomas soportados | no disponible |
| Licencia | LTX-2 Community License Agreement (Lightricks), con restricciones del anexo A |
| Formato de pesos | safetensors (`ltx-2.3-spatial-upscaler-x2-1.1.safetensors`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del componente. Por su nombre y por formar parte del ecosistema LTX-2.3, se trata de un módulo de superresolución o escalado espacial x2 integrado en un pipeline de difusión de vídeo, pero la model card del espejo no describe capas, tipo de red ni mecanismo de atención. Tampoco se documentan datos de entrenamiento, número de tokens, composición del dataset ni procesos de alineación como RLHF o DPO.

El único dato técnico verificable es la integridad del fichero: 995.743.560 bytes con hash sha256 `5f416311fa8172b65af67530758964708d29a317b830d689a51143b7f91913ed`, declarado idéntico byte a byte al fichero upstream. No se documenta ninguna innovación técnica adicional en la información proporcionada.

## Capacidades

- Escalado espacial x2 de contenido generado o procesado por el pipeline LTX-2.3, según la función implícita en el nombre del fichero.
- Integración como etapa de mejora de resolución dentro de un flujo de generación de vídeo de Lightricks.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.
- No se documenta modo thinking, audio ni otras capacidades especiales.
- Cualquier capacidad adicional debe consultarse en la documentación del modelo base Lightricks/LTX-2.3.

## Casos de uso

- Mejora de resolución en pipelines de vídeo generativo: el componente se insertaría como etapa de upscaling x2 tras la generación base de LTX-2.3 para obtener fotogramas de mayor resolución antes del ensamblado final.
- Restauración de material de archivo audiovisual: aplicado sobre secuencias de baja resolución, permitiría duplicar la resolución espacial manteniendo la coherencia temporal que aporta el pipeline de difusión de vídeo.
- Previsualización rápida en producción creativa: generar a resolución reducida y escalar x2 con este módulo para iterar más rápido en estudios de animación o publicidad.
- Replicación de infraestructura (mirroring): el propio repositorio documenta un caso de uso real, mantener una copia local del fichero para evitar depender de la descarga desde el repositorio upstream.
- Integración en flujos de postproducción con herramientas de vídeo: serviría como paso intermedio de superresolución dentro de cadenas que ya utilicen LTX-2.3.
- Archivo y auditoría de artefactos: al incluir hash sha256 y licencia completa en el repositorio, facilita la verificación de procedencia en entornos con requisitos de compliance.
- No se documentan casos de uso fuera del ámbito de vídeo o imagen, dado que el componente no es un modelo de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el fichero ocupa ~1 GB en disco, pero el consumo en memoria depende del pipeline completo de LTX-2.3, no solo de este componente.
- GPU recomendadas: no disponible en la información proporcionada; debe consultarse la documentación de Lightricks/LTX-2.3.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan en esta fuente; el formato safetensors es compatible con cargadores estándar de PyTorch y con el pipeline oficial de LTX-2.3.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano del artefacto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NTRanch/ltx-2.3-spatial-upscaler-x2-1.1 | Espejo de upscaler x2 de LTX-2.3 | ~1 GB (1 fichero) | LTX-2 Community License | Hugging Face (mirror) |
| Lightricks/LTX-2.3 | Modelo base de difusión de vídeo | no disponible | LTX-2 Community License | Hugging Face (upstream) |
| Otros upscalers espaciales x2 | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar parámetros, contexto o rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni admite prompts conversacionales; su uso está ligado al pipeline de vídeo de LTX-2.3.
- El repositorio es un espejo no oficial publicado por un tercero (NTRanch), no por Lightricks; la responsabilidad de mantenimiento y actualización no recae en el autor original.
- La licencia LTX-2 Community License Agreement incluye restricciones de uso aceptable (anexo A) que vinculan a cualquier usuario del fichero; es imprescindible revisar `LICENSE.txt` antes de un uso comercial.
- El autor declara no ser una "Commercial Entity" bajo el acuerdo, lo que puede condicionar el régimen de uso que se aplique al redistribuir o desplegar el fichero.
- No hay información sobre sesgos, alucinaciones o limitaciones idiomáticas porque no es un modelo generativo de texto.
- Riesgo de desactualización: al ser una copia estática de un único fichero, no incorporará correcciones o nuevas versiones publicadas upstream.
- Verificar siempre el hash sha256 antes de usar el fichero en producción para garantizar la integridad declarada.

## Enlaces

- Repositorio espejo: https://huggingface.co/NTRanch/ltx-2.3-spatial-upscaler-x2-1.1
- Modelo base upstream: https://huggingface.co/Lightricks/LTX-2.3
- Fichero original en el repositorio upstream: `ltx-2.3-spatial-upscaler-x2-1.1.safetensors` dentro de Lightricks/LTX-2.3
- Licencia completa: `LICENSE.txt` incluido en el repositorio espejo (LTX-2 Community License Agreement, con anexo A)

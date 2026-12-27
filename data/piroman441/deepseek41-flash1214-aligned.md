# piroman441/deepseek41-flash1214-aligned

## Resumen

`piroman441/deepseek41-flash1214-aligned` es un repositorio de pesos parciales ("payload") para el checkpoint `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicado por el usuario piroman441 el 26 de diciembre de 2026 bajo licencia MIT. No se trata de un modelo completo, sino de un conjunto de 26 matrices `attn.wo_b` (peso `F8_E4M3` de forma `[5120, 8192]` y escala `F8_E8M0` de forma `[160, 256]`) correspondientes a las capas 10 a 35, empaquetadas en `wo_b_l10_35_1214.safetensors` con un total de 1.091.589.280 bytes.

El payload está pensado para cargarse mediante un perfil nativo "WO-B aligned" (descrito en `profile.json`, con intensidad 1.0 y particiones TP4); las peticiones que no usen ese perfil recurren a los pesos base sin modificar. Por tanto, su relevancia es de nicho: sirve para reproducir una configuración de alineamiento concreta sobre el modelo base, no como sustituto del mismo. La model card no documenta el método de alineamiento, los datos empleados ni evaluaciones.

Al no existir información sobre arquitectura completa, hiperparámetros, contexto o entrenamiento, esta ficha recoge únicamente lo verificable en la información disponible y marca el resto como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (payload parcial de matrices `attn.wo_b`, capas 10-35) |
| Parametros totales | no disponible (payload de 26 matrices `[5120, 8192]` en `F8_E4M3`, 1.091.589.280 bytes) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos `F8_E4M3` con escalas `F8_E8M0`; no se indican otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`wo_b_l10_35_1214.safetensors`) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado de extremo a extremo, sino un payload de alineamiento que sustituye parcialmente las proyecciones de salida de atención (`attn.wo_b`) en las capas 10 a 35 de `deepseek-ai/DeepSeek-V4.1-Flash-1214`. Esas 26 matrices tienen forma `[5120, 8192]` y se almacenan en `F8_E4M3` con escalas `F8_E8M0` de forma `[160, 256]`, un esquema de cuantización de bloques típico de FP8. El payload se acompaña de `profile.json` (capas 10-35, intensidad 1.0, particiones TP4) y `payload-download.json` (fichero, bytes y suma SHA-256).

La model card indica que el checkpoint base no se modifica y que el payload solo se aplica cuando se activa el perfil nativo WO-B; en caso contrario, se usan los pesos base. No se especifican la arquitectura del modelo base, el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF, DPO u otras técnicas de alineamiento. El SHA-256 publicado del fichero de pesos es `5aa90a52eda65946585a73ca5838c781277a3ca2f6b0ea944dd06dda29253431`.

## Capacidades

- Aplicación de un ajuste de alineamiento sobre las capas 10-35 del modelo base `DeepSeek-V4.1-Flash-1214` mediante matrices `wo_b` modificadas.
- Funcionamiento condicional: con perfil WO-B activo se aplica el payload; sin él, el modelo responde con los pesos base.
- Compatibilidad con particionado tensor paralelo TP4, según `profile.json`.
- Capacidades de generación de texto, razonamiento, código, matemáticas o visión: no disponibles en la información proporcionada.
- Soporte de tool calling, agentes o modo thinking: no disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Reproducción experimental de alineamiento: investigadores que quieran evaluar el efecto de aplicar las matrices `wo_b` alineadas en las capas 10-35 de DeepSeek-V4.1-Flash-1214 pueden cargar el payload con el perfil nativo WO-B y comparar frente a los pesos base.
- Auditoría de artefactos de terceros: el repositorio incluye SHA-256 y recuento de tensores, lo que permite verificar la integridad del fichero antes de integrarlo en un pipeline de inferencia propio.
- Despliegue con tensor paralelo TP4: el perfil define particiones TP4, adecuado para entornos con cuatro GPUs que sirvan el modelo base con este ajuste.
- Investigación sobre cuantización FP8 a nivel de bloque: las matrices `F8_E4M3` con escalas `F8_E8M0` de forma `[160, 256]` sirven como caso de estudio para validar implementaciones de escalado de bloques.
- Comparación controlada de perfiles: al permitir alternar entre pesos base y payload sin cambiar el checkpoint, se pueden diseñar pruebas A/B de comportamiento del modelo en las mismas condiciones de servicio.
- Integración en entornos de experimentación interna: dado el tamaño reducido del payload (1,1 GB), encaja en flujos de trabajo donde no se quiere redistribuir el checkpoint completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El payload ocupa 1.091.589.280 bytes (aproximadamente 1,02 GiB) y requiere, además, el checkpoint base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, cuyo tamaño no está indicado.
- VRAM total para inferencia: no disponible, al depender del modelo base y de su cuantización.
- El perfil define particiones TP4, lo que sugiere despliegue sobre cuatro GPUs; no se especifican modelos concretos de GPU.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles; la carga requiere un perfil nativo WO-B no documentado públicamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `piroman441/deepseek41-flash1214-aligned` | Payload parcial de pesos `wo_b` (capas 10-35) | 26 matrices `[5120, 8192]` en FP8 | no disponible | MIT | Hugging Face |
| `deepseek-ai/DeepSeek-V4.1-Flash-1214` | Checkpoint base al que aplica el payload | no disponible | no disponible | no disponible en la información | Referenciado en la model card |
| Otros payloads o LoRAs de alineamiento | Ajustes parciales | no disponible | no disponible | variable | no disponible |

## Limitaciones y advertencias

- No es un modelo autónomo: sin el checkpoint base y sin el perfil nativo WO-B, el payload no produce inferencia por sí solo.
- Existe una discrepancia entre el etiquetado (`deepseek-v4.1`) y el nombre del repositorio (`deepseek41-flash1214-aligned`); conviene verificar la correspondencia antes de usarlo.
- El repositorio tiene 0 descargas y 0 likes, y fue publicado y actualizado con minutos de diferencia; no hay evidencia pública de validación por terceros.
- No se documenta qué método de alineamiento se aplicó ni con qué datos, por lo que no se pueden evaluar sesgos introducidos ni riesgos de alucinación.
- El repositorio no indica idiomas soportados ni longitud de contexto; cualquier decisión de producción debe basarse en la documentación del modelo base.
- La licencia MIT del payload no implica necesariamente que el checkpoint base tenga la misma licencia; deben revisarse por separado las condiciones del modelo subyacente.
- Riesgo de suministro de artefactos: conviene comprobar la integridad con el SHA-256 proporcionado antes de cargar los pesos en un entorno de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/piroman441/deepseek41-flash1214-aligned
- Modelo base referenciado: `deepseek-ai/DeepSeek-V4.1-Flash-1214` (ruta indicada en la model card; sin URL explícita en la información disponible)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.

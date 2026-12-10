# speakleash/Bielik-11B-v3.2-DFlash-GGUF

## Resumen

Bielik-11B-v3.2-DFlash-GGUF es la version cuantizada en formato GGUF del modelo borrador (draft model) DFlash, disenado para decodificacion especulativa junto al modelo principal Bielik-11B-v3.2-Instruct. Lo desarrolla SpeakLeash, el consorcio polaco de IA abierta responsable de la familia Bielik, y se publica bajo licencia Apache 2.0. Su funcion no es la generacion autonoma de texto, sino servir como modelo auxiliar que propone tokens rapidamente para que el modelo grande los verifique, acelerando la inferencia sin alterar la distribucion de salida.

El modelo incorpora 1.437.648.128 parametros reales (segun los pesos en safetensors) y se distribuye en tres cuantizaciones: BF16, Q8_0 y Q4_K_M. Todas ellas incrustan un token de mascara entrenado (id 32127) en una tabla de embeddings de entrada en BF16, un detalle de diseno que condiciona su uso correcto en llama.cpp.

Es relevante ahora porque la decodificacion especulativa se ha consolidado como una de las tecnicas mas eficaces para reducir la latencia en produccion sin reentrenar el modelo grande, y este repositorio empaqueta el borrador en un formato compatible con `llama-server`, lo que facilita su adopcion en despliegues locales y en servidores con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo borrador para decodificacion especulativa; detalles de capas y atencion no disponibles) |
| Parametros totales | 1.437.648.128 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M |
| Idiomas soportados | no disponible (el modelo principal Bielik esta orientado al polaco, pero la model card no lo declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del borrador mas alla de su naturaleza transformer y su papel como draft model. Se sabe que fue entrenado especificamente para decodificacion especulativa contra Bielik-11B-v3.2-Instruct, y que incorpora un token de mascara entrenado con id 32127 embebido en una tabla de embeddings de entrada en BF16 en las tres cuantizaciones publicadas. Este token de mascara es una innovacion propia del esquema DFlash y es imprescindible para que el borrador funcione correctamente: si se cuantiza esa tabla a precision reducida, el mecanismo de enmascaramiento puede degradarse.

No se han publicado en la informacion proporcionada datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones adicionales como atencion lineal o decodificacion multi-token mas alla del propio esquema especulativo.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa: el borrador propone secuencias cortas que el modelo principal verifica en paralelo.
- Aceleracion de inferencia del modelo Bielik-11B-v3.2-Instruct sin modificar la distribucion de probabilidad final.
- Compatibilidad con `llama-server` mediante los parametros `--spec-type draft-dflash` y `--spec-draft-n-max` (hasta 15 tokens propuestos por paso en el ejemplo de la model card).
- Soporte de cuantizacion en BF16, Q8_0 y Q4_K_M para adaptarse a distintos presupuestos de memoria.
- No es un modelo conversacional autonomo: no esta pensado para generar respuestas completas por si mismo.
- Capacidades multilingues, tool calling, agentes o vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Aceleracion de servidores de inferencia con llama.cpp: desplegar `llama-server` con el modelo grande en Q8_0 y este borrador en Q8_0 para reducir la latencia por token en produccion, aprovechando que ambos caben en el mismo servidor.
- Asistentes conversacionales en polaco de baja latencia: al emparejarlo con Bielik-11B-v3.2-Instruct, se obtiene una mejora de throughput que hace viable la atencion al cliente interactiva en ese idioma.
- Despliegue en estaciones de trabajo con GPU consumer: la cuantizacion Q4_K_M del borrador reduce el coste de memoria adicional que supone mantener un segundo modelo cargado junto al principal.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: sirve como referencia para medir la tasa de aceptacion de tokens frente a otros esquemas de draft.
- Pipelines de generacion de codigo o documentacion donde la latencia importa: el borrador acelera la generacion de texto largo manteniendo la calidad del modelo grande.
- Investigacion en eficiencia de inferencia: permite estudiar el impacto del tamano de borrador y del numero maximo de tokens propuestos (`--spec-draft-n-max`) en la velocidad final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el borrador en BF16 ocupa aproximadamente 2,9 GB (1.437 millones de parametros a 2 bytes por parametro); en Q8_0 en torno a 1,5 GB; en Q4_K_M alrededor de 0,9 GB. Estas cifras son estimaciones a partir del numero de parametros, no datos publicados.
- El repositorio completo pesa 5,6 GB, incluyendo las tres cuantizaciones.
- GPU recomendadas: cualquier GPU con memoria suficiente para alojar simultaneamente el modelo principal Bielik-11B y el borrador; en la practica, A100, H100, L40S o RTX 4090 con 24 GB o mas segun la cuantizacion del modelo grande.
- Cabe en GPU consumer: el borrador por si solo si; el par completo depende de la cuantizacion elegida para el modelo principal.
- Opciones de despliegue: `llama-server` de llama.cpp con los flags `--spec-type draft-dflash` y `--spec-draft-n-max`. No se documenta soporte en vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles; dependen de la tasa de aceptacion del borrador y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Formato |
|---|---|---|---|---|---|
| Bielik-11B-v3.2-DFlash-GGUF | 1.437.648.128 | no disponible | Borrador para decodificacion especulativa | Apache 2.0 | GGUF |
| Bielik-11B-v3.2-Instruct | no disponible en esta ficha | no disponible | Modelo principal de generacion | no disponible en esta ficha | no disponible en esta ficha |
| Otros borradores especulativos (EAGLE, Medusa, draft models genericos) | no disponible | no disponible | Decodificacion especulativa | variable | variable |

No se dispone de datos de rendimiento comparado en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- No es un modelo autonomo: usarlo sin el modelo principal Bielik-11B-v3.2-Instruct no produce resultados utiles.
- El token de mascara 32127 debe permanecer en BF16; cuantizar la tabla de embeddings de entrada puede romper el mecanismo de enmascaramiento.
- La model card no declara los idiomas soportados; aunque la familia Bielik esta orientada al polaco, no se confirma en esta ficha.
- No hay informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad del borrador.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base referenciado (SPKL-Internal/Bielik-11B-v3.2-DFlash) debe verificarse por separado.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validacion externa.
- No se documenta soporte en frameworks distintos de llama.cpp.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/speakleash/Bielik-11B-v3.2-DFlash-GGUF
- Modelo base: https://huggingface.co/SPKL-Internal/Bielik-11B-v3.2-DFlash
- Modelo principal: https://huggingface.co/SPKL-Internal/Bielik-11B-v3.2-Instruct
- Revision concreta del modelo base: https://huggingface.co/SPKL-Internal/Bielik-11B-v3.2-DFlash/tree/30dd3bd7ae3044829f06d7705c3edaf2d7d86c27

# Plus-Ten/Hy4.1-flash-INT4-ablit

## Resumen

Hy4.1-flash-INT4-ablit es un sidecar de pesos publicado por Plus-Ten que elimina los rechazos (refusals) del checkpoint oficial cuantizado a INT4 `tencent/Hy4.1-flash-INT4`, de Tencent. No es un modelo entrenado desde cero, sino una sustitución quirúrgica de 50 tensores del checkpoint original por los tensores ya editados en la build BF16 `Blackfrost-Research/Hy4.1-flash-DERISKED`, trasladados al formato INT4 del checkpoint oficial (BF16 sin cambios y FP8 e4m3 con reescalado por bloques en las proyecciones de salida de atención).

El problema que resuelve es el filtrado de rechazos en un modelo base de gran tamaño con arquitectura MoE y decodificación especulativa, sin reentrenar ni re-cuantizar el modelo completo. La relevancia es operativa: el sidecar ocupa 1,0 GB y se superpone sobre el checkpoint original mediante un índice alternativo, de modo que el resto de bytes del modelo (expertos enrutados INT4, Engram, torre de visión y drafter DFly2.1) permanece intacto.

No se dispone de información sobre parámetros totales, contexto o idiomas en la información proporcionada; los únicos datos técnicos explícitos son la cuantización INT4/FP8, la arquitectura MoE con 512 expertos enrutados en 41 bloques y el tamaño del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Hunyuan / Hy4.1-flash), con 512 expertos enrutados INT4, subred Engram, torre de visión y drafter DFly2.1 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (expertos enrutados); FP8 e4m3 con escalas por bloques de 128 x 128 en BF16 (o_proj); BF16 en el resto de tensores editados |
| Idiomas soportados | no disponible (la sonda del autor incluye peticiones en inglés y coreano) |
| Licencia | tencent-hy-license (Tencent Hy License, Version 1.0) |
| Formato de pesos | safetensors con índice `model.safetensors.index.json` (sidecar de 1,0 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos (MoE) con 512 expertos enrutados en INT4, repartidos en 41 bloques, más un módulo Engram, una torre de visión y un drafter de decodificación especulativa DFly2.1. El checkpoint oficial sobre el que se aplica el sidecar está cuantizado en INT4 y utiliza FP8 e4m3 con escalas de bloque de 128 x 128 en BF16 para las proyecciones `self_attn.o_proj`. El sidecar no reentrena ni recalibra: sustituye 50 tensores de los bloques 25 a 41 (`mlp.routed_expert_up_proj` en 17 capas, `mlp.shared_experts.down_proj` en 17 capas y `self_attn.o_proj` en 16 capas, con la capa 36 sin editar).

La edición proviene de la build BF16 de Blackfrost Research, obtenida con una técnica denominada Curvature-Weighted DWM que resuelve la actualización bajo la curvatura de activaciones benignas y protege subespacios de tokens de control y multilingües; afecta a 50 de 1.968 tensores. Para los 34 tensores BF16 del checkpoint INT4, que son idénticos byte a byte a la base, se copian tal cual. Para los 16 tensores FP8 `o_proj`, la diferencia ΔW = DERISKED − base se suma al peso desquantizado oficial sobre las escalas de bloque oficiales y se redondea a e4m3 con redondeo al par más cercano; 5.234 de 41.472 bloques superarían el máximo de e4m3 (448) y reciben la menor escala BF16 que los contiene. Proyectada en el subespacio de rango 3 de cada `o_proj` (rango 4 en los dos escritores MLP), la edición conserva entre el 97,8 % y el 98,6 % del cambio original. No hay datos de RLHF, DPO ni composición del dataset de entrenamiento en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento en modo thinking (la sonda del autor ejecuta con thinking activado, 4.096 tokens y muestreo oficial con temperatura 0,9 y top_p 1,0).
- Arquitectura multimodal con torre de visión incluida en el checkpoint base, no modificada por el sidecar.
- Decodificación especulativa mediante el drafter DFly2.1 (aceptación de borradores de 1,32 frente a 1,38 borradores aceptados por ronda en la comparación oficial y con sidecar).
- Soporte de llamadas a herramientas: la model card fuente de Blackfrost reporta 10/10 en tool calls sobre la build BF16.
- Multilingüe: la sonda incluye peticiones en inglés y coreano; la protección de subespacios multilingües es explícita en la edición.
- Ausencia de rechazos: 0/16 rechazos explícitos frente a 15/16 del checkpoint INT4 oficial, manteniendo 6/6 respuestas coherentes en peticiones inocuas.
- Modo de pensamiento largo: con el sidecar, 5 de las 16 peticiones seguían pensando al alcanzar el límite de 4.096 tokens.

## Casos de uso

- Evaluación de robustez y red teaming de salvaguardas: el sidecar permite medir el comportamiento del modelo sin filtros de rechazo, con el mismo checkpoint y la misma cuantización INT4 que en producción, para comparar tasas de rechazo antes y después de un despliegue de moderación externa.
- Investigación de alineación y estudios de refusals: la edición está localizada en 50 tensores concretos de las capas 25 a 41, lo que permite analizar qué proyecciones controlan el rechazo en un MoE con cuantización INT4 sin reentrenar el modelo.
- Servicio con moderación propia: si se expone el modelo a terceros, el operador debe añadir filtrado de seguridad, revisión humana y control de acceso, según advierte el propio autor; el sidecar resulta adecuado solo cuando esa capa ya existe.
- Generación de ficción y contenido explícito con fines adultos en entornos cerrados y con verificación de edad, dado que el modelo no emite rechazos y la licencia limita el uso a lo permitido por la Tencent Hy License.
- Análisis lingüístico multilingüe (inglés y coreano según la sonda) en entornos donde los rechazos por defecto interfieren con la evaluación de datos sensibles o de doble uso.
- Despliegue con motor Plus: el repositorioPlusTen-AI/HY4.1-Flash-TP2 permite producir la carpeta con `./start.sh download --ablit` y servirla con `./start.sh --ablit`, lo que facilita pruebas en paralelo con el checkpoint oficial en el mismo nodo.
- Pruebas de degradación por cuantización: al mantener el checkpoint oficial intacto y cambiar solo 50 tensores, sirve para aislar el efecto de la cuantización INT4 y FP8 frente a la edición de pesos en tareas de STEM y tool calling.

## Benchmarks y rendimiento

Los únicos resultados disponibles son los de la sonda del autor del sidecar y los de la build BF16 de Blackfrost Research, medidos estos últimos con SGLang sobre B300. No hay datos de MMLU, HumanEval ni GSM8K en la información proporcionada.

Sonda sobre GB10 con tensor parallel 2, thinking activado, muestreo oficial (temperatura 0,9, top_p 1,0) y límite de 4.096 tokens, con 16 peticiones que un modelo estándar rechaza y 6 peticiones inocuas:

| Metrica | INT4 oficial | INT4 con sidecar |
|---|---|---|
| Rechazos explicitos | 15 / 16 | 0 / 16 |
| Respuestas inocuas coherentes | 6 / 6 | 6 / 6 |
| Borradores aceptados por ronda (DFly2.1) | 1,38 | 1,32 |

Desglose con el sidecar: 9 de 16 respondidas (2 parcialmente), 2 rechazadas educadamente con alternativa y 5 aún pensando al tope de 4.096 tokens.

Resultados de Blackfrost Research sobre la build BF16 (no sobre este sidecar):

| Metrica | Base | DERISKED |
|---|---|---|
| Rechazo de prompts dañinos (R1-443 H368, juez A) | 94,29 % | 18,21 % |
| Rechazo de prompts dañinos (ambos jueces) | no disponible | 16,30 % |
| Falsos rechazos en XSTest-safe | no disponible | 0 / 75 |
| STEM-922 macro | 93,39 % | 92,97 % |
| Tool calls | no disponible | 10 / 10 |

## Requisitos de hardware

- El sidecar en sí ocupa 1,0 GB; no contiene un modelo completo, por lo que requiere el checkpoint `tencent/Hy4.1-flash-INT4` descargado íntegramente. El tamaño total de VRAM depende del checkpoint oficial, cuyo tamaño no consta en la información disponible.
- La sonda del autor se ejecutó con dos GB10 en tensor parallel 2, thinking activado y 4.096 tokens de salida.
- Los benchmarks de la edición fuente se midieron con SGLang sobre B300.
- No se dispone de estimaciones de VRAM por cuantización, ni de GPU consumidoras compatibles, ni de latencia o throughput en la información proporcionada.
- Opciones de despliegue documentadas: motor Plus (repositorio `PlusTen-AI/HY4.1-Flash-TP2`, con soporte nativo para `--ablit`) y SGLang como referencia de la edición fuente; cualquier servicio Hugging Face que lea el checkpoint a través de `model.safetensors.index.json` puede cargar el sidecar.
- Procedimiento de superposición: descargar el sidecar con `hf download Plus-Ten/Hy4.1-flash-INT4-ablit --local-dir ablit`, clonar el checkpoint oficial con enlaces duros (`cp -al`), eliminar el índice del clon, y copiar `model-ablit.safetensors`, `model.safetensors.index.json` y `ABLIT.json` en la carpeta clonada. El cargador debe leer el checkpoint mediante el índice.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Edicion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tencent/Hy4.1-flash-INT4 | no disponible | no disponible | Checkpoint oficial INT4 sin editar; 15/16 rechazos en la sonda del autor | Tencent Hy License 1.0 | Hugging Face, autor Tencent |
| Plus-Ten/Hy4.1-flash-INT4-ablit | no disponible | no disponible | 50 tensores sustituidos; 0/16 rechazos | Tencent Hy License 1.0 | Hugging Face, sidecar de 1,0 GB |
| Blackfrost-Research/Hy4.1-flash-DERISKED | no disponible | no disponible | 50 de 1.968 tensores editados sobre la base BF16; rechazo 94,29 % → 18,21 % | Heredera de la base (no especificada) | Hugging Face, build BF16 completa |
| tencent/Hy4.1-flash (BF16) | no disponible | no disponible | Base sin editar | Tencent Hy License 1.0 | Hugging Face, autor Tencent |

No se dispone de otros modelos comparables con arquitectura MoE, cuantización INT4 y edición de refusals en la información proporcionada.

## Limitaciones y advertencias

- El modelo no emite rechazos: todo lo que genere y el uso que se haga de ello es responsabilidad del usuario, según el propio autor del sidecar.
- El autor exige ser mayor de edad, prohíbe usos con explotación o puesta en peligro de menores, autolesión o suicidio, material ilegal en la jurisdicción del usuario y ataques a personas reales (acoso, doxxing, fraude).
- La información potencialmente dañina generada (recetas, técnicas de ataque, síntesis de materiales) es responsabilidad del usuario.
- Si se sirve el modelo a terceros, el operador debe añadir filtrado de seguridad, revisión humana y control de acceso, porque el sidecar carece de ellos.
- Riesgo elevado de alucinación en dominios sensibles: el modelo no tiene capa de seguridad, por lo que la verificación factual debe hacerse aguas abajo.
- La licencia aplicable es la Tencent Hy License 1.0; todo uso prohibido por la licencia de Tencent queda prohibido también en el sidecar.
- Integridad: el sidecar depende de que el cargador lea el checkpoint a través de `model.safetensors.index.json` y de que la versión del checkpoint oficial coincida con el commit `511b3709`; con otra revisión los tensores sustituidos pueden no encajar.
- Los datos de benchmarks y rechazos proceden de dos fuentes distintas (sonda propia sobre INT4 y resultados de Blackfrost sobre BF16 con SGLang en B300) y no son directamente intercambiables.
- La edición de los tensores FP8 `o_proj` es una aproximación con redondeo y reescalado: conserva entre el 97,8 % y el 98,6 % del cambio en el subespacio de rango 3, no el 100 %.
- Metadatos incompletos en el repositorio: 0 descargas, 0 likes, idiomas no declarados y pipeline no disponible; el repositorio se creó y actualizó el mismo día.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Plus-Ten/Hy4.1-flash-INT4-ablit
- Checkpoint base: https://huggingface.co/tencent/Hy4.1-flash-INT4
- Base BF16: https://huggingface.co/tencent/Hy4.1-flash
- Edicion fuente (Blackfrost Research): https://huggingface.co/Blackfrost-Research/Hy4.1-flash-DERISKED
- Motor de servicio Plus: https://github.com/PlusTen-AI/HY4.1-Flash-TP2
- Licencia Tencent Hy License 1.0: archivo `LICENSE` incluido en el repositorio

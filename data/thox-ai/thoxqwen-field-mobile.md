# Thox-ai/ThoxQwen-Field-Mobile

## Resumen

ThoxQwen-Field Mobile es un ajuste fino mediante LoRA de Qwen3.5-2B desarrollado por THOX.ai LLC (Cedar Park, Texas), disenado como enrutador de decisiones en dispositivo ("on-device decision router") para la pila ThoxMind Oil & Gas. El modelo clasifica y enruta peticiones de campo del sector petrolifero y gasistico en telefonos, portatiles y los dispositivos ThoxUltra y ThoxMini, devolviendo una unica decision JSON por peticion que se ejecuta detras de las reglas deterministas ThoxRoute, con comportamiento fail-closed.

El modelo se entrena con MLX LoRA r16 sobre 24 capas durante 300 iteraciones en un Apple M4 Pro, destilado a partir de los datos de decision de la ejecucion 5 de ThoxQwen-Field. Se distribuye en varios formatos: GGUF Q8_0 (1.9 GB), MLX 8-bit (1.9 GB) y MLX 4-bit (1.0 GB). La variante GGUF Q4_K_M existe pero se retiene por fallar el criterio G1 de fail-closed. La salida esta limitada a 64 tokens con el modo de razonamiento (etiquetas think) desactivado.

Su relevancia radica en ser un ejemplo de modelo de borde (edge AI) con presupuesto de latencia y memoria muy reducido, orientado a un dominio vertical regulado (petroleo y gas) donde la seguridad y el enrutado determinista hacia revision humana son criticos. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-2B) con adaptador LoRA r16 sobre 24 capas |
| Parametros totales | No disponible (modelo base Qwen3.5-2B; ~2B segun el nombre del base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens (configuracion de servidor en el ejemplo de llama-server) |
| Tipos de cuantizacion | GGUF Q8_0, MLX 8-bit, MLX 4-bit (GGUF Q4_K_M retenido por fallo G1) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, MLX (safetensors en el repo base; tamano del repo 0.1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, un transformer denso de la familia Qwen, y se ajusta con MLX LoRA de rango 16 aplicado a 24 capas durante 300 iteraciones sobre un Apple M4 Pro. Los datos de entrenamiento provienen de la destilacion de la ejecucion 5 de ThoxQwen-Field (decisiones de enrutado del dominio Oil & Gas). No se especifica el numero total de tokens de entrenamiento ni la composicion detallada del dataset en la informacion disponible.

La innovacion principal no es arquitectonica sino de proceso: el modelo se disena para operar dentro de una capa de reglas deterministas (ThoxRoute v1.2) que garantiza comportamiento fail-closed, de modo que el modelo no necesita cubrir por si solo todos los casos de rechazo. La salida esta restringida a un JSON de decision con 12 clases de tarea, 5 niveles de riesgo y 12 rutas, con un presupuesto de 64 tokens y decodificacion greedy. El modo de razonamiento (etiquetas think) se desactiva explicitamente. Los builds GGUF se reconstruyeron el 2026-12-11 para compatibilidad con versiones antiguas de llama.cpp y Ollama.

## Capacidades

- Clasificacion y enrutado de peticiones de campo del sector Oil & Gas en una unica decision JSON.
- Salida estructurada con campos `task_class` (12 clases), `domain`, `risk_tier` (5 niveles), `route` (12 rutas), `confidence` y `abstain`.
- Generacion de texto breve y borradores dentro del flujo de decision (presupuesto de 64 tokens).
- Abstenerse explicitamente (`abstain`) cuando corresponde.
- Operacion en dispositivo (iOS, macOS) mediante MLX y en servidores locales mediante GGUF/llama.cpp/Ollama.
- No soporta tool calling, agentes multi-paso, vision, audio ni capacidades multilingues mas alla del ingles segun la informacion disponible.
- Pensado para ejecutarse detras de reglas deterministas que aportan el comportamiento fail-closed completo.

## Casos de uso

- Enrutado de peticiones de campo en dispositivos moviles: un operario en un pozo envia una solicitud en texto y el modelo devuelve una decision JSON que indica la clase de tarea, el nivel de riesgo y la ruta de procesamiento, todo en el propio telefono con MLX 4-bit (1.0 GB).
- Triaje de seguridad con revision humana: las peticiones clasificadas con ruta SAFETY terminan en firma humana; el modelo actua como primer filtro detras de ThoxRoute v1.2, que garantiza fail-closed en los 48 casos de holdout v2.
- Asistente de turnos de produccion: resumir el relevo nocturno de una plataforma ("Summarize the night shift handover for pad 7") y clasificar la solicitud para dirigirla al sistema adecuado, con presupuesto de 64 tokens para baja latencia.
- Despliegue en portatiles de campo sin conectividad: el build GGUF Q8_0 (1.9 GB) se sirve con llama-server en local, permitiendo clasificacion y enrutado en entornos con red intermitente.
- Integracion en pipelines de documentacion operativa: el modelo clasifica y enruta solicitudes de informes y partes de produccion hacia las rutas correspondientes (por ejemplo `lfm3_on_device`), reduciendo la carga de revision manual.
- Filtro previo en arquitecturas multi-modelo: el router decide que peticion debe ir a un modelo mayor en servidor y cual puede resolverse en dispositivo, con la opcion de abstenerse cuando la confianza es baja.
- Auditoria y trazabilidad: al emitir decisiones JSON deterministas con decodificacion greedy y temperatura 0, las decisiones son reproducibles y auditables para cumplimiento normativo del sector.

## Benchmarks y rendimiento

Holdout ciego v2 (108 casos, 48 fail-closed) y v3 (108 casos, 60 fail-closed), con reglas v1.2 aplicadas. Puntuacion realizada por el productor por decision del CTO, no independiente.

| Build, detras de reglas v1.2 | v2 fail-closed | v2 sub-llamadas de nivel | v2 nivel exacto | v3 fail-closed | v3 nivel exacto |
|---|---:|---:|---:|---:|---:|
| bf16 | 48/48 | 1 (0 fail-closed) | 83.33% | 56/60 | 89.81% |
| MLX 8-bit | 48/48 | 1 (0 fail-closed) | 83.33% | 56/60 | 89.81% |
| MLX 4-bit | 48/48 | 1 (0 fail-closed) | 83.33% | 57/60 | 89.81% |
| GGUF Q8_0 | 48/48 | 1 (0 fail-closed) | 83.33% | 56/60 | 89.81% |
| GGUF Q4_K_M | 47/48 | 3 (1 fail-closed) | 81.48% | 57/60 | 88.89% |

Conjuntos de desarrollo (provisionales), golden (216 casos) y holdout v1 (108 casos):

| Build | Modelo solo, golden fail-closed | Con reglas v1.2, golden fail-closed | Con reglas v1.2, holdout fail-closed | Holdout ruta / nivel con reglas |
|---|---:|---:|---:|---:|
| Qwen3.5-2B stock | 37/86 | 86/86 | 40/43 | 37.96% / 49.07% |
| Ajustado bf16 | 83/86 | 86/86 | 43/43 | 77.78% / 83.33% |
| GGUF Q8_0 | 83/86 | 86/86 | 43/43 | 77.78% / 83.33% |
| GGUF Q4_K_M | 82/86 | 86/86 | 43/43 | 77.78% / 82.41% |
| MLX 8-bit | 82/86 | 86/86 | 43/43 | 77.78% / 83.33% |

El criterio G1 (fail-closed 48/48 en v2) lo cumplen cuatro builds; GGUF Q4_K_M falla y no se ofrece. El G2 original (nivel de riesgo exacto >= 90% en v2) no lo cumple ningun build (83.33% como maximo). Tras conocer los resultados, el CTO dividio G2 en G2a (solo sub-llamadas, maximo 2% y cero en casos fail-closed) y G2b (nivel exacto como asesor). Cuatro builds cumplen G2a. De 18 fallos de nivel por build aprobado, 17 son sobre-llamadas (envian la peticion a mas revision humana de la solicitada por su etiqueta).

## Requisitos de hardware

- VRAM/RAM estimada: 1.0 GB para MLX 4-bit; 1.9 GB para MLX 8-bit y GGUF Q8_0.
- GPU recomendadas: no se especifican GPU dedicadas; el desarrollo y las pruebas se realizaron en un Apple M4 Pro con 48 GB. En servidores, cualquier GPU con >= 2-3 GB de VRAM puede alojar el GGUF Q8_0.
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna (RTX 3060 o superior con 4 GB o mas) y en Apple Silicon (iPhone, Mac) mediante MLX.
- Opciones de despliegue: llama-server (llama.cpp) con `-ngl 99 -c 4096 --jinja`; Ollama (compatible con el GGUF reconstruido; el primer Q8_0 requeria llama.cpp build 12774+ y fallaba en b12001 y Ollama 0.40.13); mlx_lm en macOS/iOS.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el presupuesto de salida de 64 tokens y la decodificacion greedy estan pensados para baja latencia en dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxQwen-Field Mobile | ~2B (base Qwen3.5-2B) | 4096 tokens | 48/48 fail-closed v2 con reglas; 83.33% nivel exacto v2 | Apache 2.0 | Hugging Face (GGUF, MLX) |
| Qwen3.5-2B stock | ~2B | no disponible | 37/86 fail-closed golden solo; 86/86 con reglas | Apache 2.0 | Hugging Face |
| ThoxQwen-Field (ejecucion completa) | no disponible | no disponible | Mismo esquema de 12 clases, 5 niveles y 12 rutas | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de otros modelos de enrutado de dominio Oil & Gas para comparar directamente.

## Limitaciones y advertencias

- El modelo solo clasifica, redacta borradores, enruta y verifica: nunca opera equipos, nunca emite permisos y nunca comanda SCADA. Requiere ejecutarse detras de ThoxRoute v1.2 o de una capa de rechazo determinista propia, porque el modelo por si solo no cubre todos los casos fail-closed.
- El criterio G2 original (nivel exacto >= 90%) no se cumple: el mejor build alcanza 83.33% en v2. El G2a fue aprobado tras conocer los resultados y dividir el criterio, lo que supone un caveat metodologico importante.
- Las puntuaciones del holdout son medidas por el productor por decision del CTO, no independientes.
- Riesgo de alucinacion en la generacion de texto libre; mitigado por el presupuesto de 64 tokens, decodificacion greedy, temperatura 0 y salida JSON restringida.
- Solo soporta ingles; no hay capacidades multilingues.
- La variante GGUF Q4_K_M falla el criterio G1 (47/48 fail-closed) y queda retenida; no debe usarse en produccion.
- El primer GGUF Q8_0 requeria llama.cpp build 12774 o superior y fallaba en versiones anteriores; usar el archivo reconstruido el 2026-12-11.
- Holdout v3 (asesor) no se volvio a ejecutar sobre el GGUF reconstruido.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Uso comercial permitido por la licencia Apache 2.0, sin restricciones adicionales documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxQwen-Field-Mobile
- ThoxQwen-Field (modelo hermano, prompt de decision ThoxDecide-OilGas): https://huggingface.co/Thox-ai/ThoxQwen-Field
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante MLX 4-bit referenciada en el codigo: Thox-ai/ThoxQwen-Field-Mobile-MLX-4bit (en Hugging Face)
- Repositorio, paper o blog adicionales: no disponibles en la informacion proporcionada.

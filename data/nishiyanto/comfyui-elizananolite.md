# nishiyanto/ComfyUI-ElizaNanoLite

## Resumen

ComfyUI-ElizaNanoLite es un repositorio de nodos personalizados para ComfyUI publicado por el usuario nishiyanto, no un modelo de lenguaje o generativo en el sentido habitual. Se presenta como un complemento ("add-on pack") de la coleccion ComfyUI-ElizaNano y agrupa ocho nodos orientados a la maquinaria de muestreo bautizada como Root-and-River 2.0 (RR2), pensada para ser auditable y con transferencia exacta en el punto de handoff entre etapas de muestreo.

El paquete se disena para convivir en paralelo con el pack original ComfyUI-ElizaNano, que conserva la aceleracion SM75 (FastEngine, ApexSM75, DBCacheV2). La propuesta Lite anade planificacion de schedules auditados, proyectores en espacio sigma, bifurcaciones con guardas de crestas y cañones, y un mecanismo de transferencia de identidad denominado RefMod V2 con captura unica de K/V y ventanas sigma por rol.

La relevancia es limitada y localizada: se trata de un desarrollo experimental con evidencia declarada solo a nivel de pruebas unitarias en CPU y nodos marcados explicitamente como pendientes de validacion en GPU T4. No hay parametros, contexto, licencia ni idiomas declarados en la informacion disponible, y el propio autor advierte de que la transferencia de identidad biometrica sin entrenamiento tiene un techo coseno de identidad base aproximado de 0,06.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (paquete de nodos ComfyUI; no es un modelo neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio de codigo de nodos, sin pesos publicados) |

Datos adicionales del repositorio:

| Campo | Valor |
|---|---|
| ID de Hugging Face | nishiyanto/ComfyUI-ElizaNanoLite |
| Autor | nishiyanto |
| Fecha de creacion | 2027-01-02 |
| Ultima actualizacion | 2027-01-02 |
| Descargas | 0 |
| Likes | 0 |
| Tags | region:us |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El paquete no describe una arquitectura de red neuronal con pesos, sino una capa de nodos sobre ComfyUI y sobre el pack ComfyUI-ElizaNano. El autor enumera ocho nodos con una responsabilidad cada uno: ElizaNanoSigmaScheduler (schedule RR auditado, con handoff cortado exactamente y ambas rejillas sigma explicitas), ElizaNanoProjectorWindow (ventana de adherencia con smoothstep en espacio sigma y brazos A/B/C/D), ElizaNanoRootRiverV2 (muestreador reconstruido: tronco Raw, handoff exacto al nudo y nudos Turbo), ElizaNanoForkGuard (guardas de eliminacion de crestas y cañones sobre lotes de hojas), ElizaNanoRRArms (emite la configuracion estandar del kit de pruebas A/B/C/D), ElizaNanoHandoffProbe (sonda W5 con puerta coseno entre v_raw y v_turbo en sigmas de handoff), ElizaNanoRefModExtractV2 (captura unica de K/V de referencia en sigma 0,559, rango b04-b21, con poda a un maximo de 128 tokens de cara) y ElizaNanoRefModV2 (aplicacion con ventanas sigma en cuatro roles y sesgo de clave normalizado por tokens).

En cuanto a entrenamiento, no se declara ningun proceso de entrenamiento de un modelo base. La model card describe correcciones de diseno frente al muestreador original: el handoff ya no depende de `flowmatch_mu_sigmas`, que segun el autor corre sobre una rejilla distinta a la nativa de ComfyUI (desviacion de hasta 0,31 sigma, hallazgo R8); los pasos de tronco se toman de forma explicita con `raw_steps` entre 2 y 6; y las bifurcaciones solo se permiten en nudos de abanico (0,8084 y 0,7036) con patadas de simplejo solo residuales, guardas de crestas y cañones, y lotes devueltos sin promediar. El core `eliza_rr2` figura como probado 49/49 en CPU, con metricas 12/12 y handoff surrogate 5/5, mientras que los nodos de pegamento estan etiquetados como pendientes de prueba en GPU T4 real.

## Capacidades

- Planificacion de schedules de difusion auditada: `eliza_rr2.make_plan()` valida el plan antes de devolverlo, forzando que el tronco termine exactamente en el handoff y que el final use solo los nudos Turbo publicados.
- Muestreo en dos etapas con transicion exacta (tronco Raw y cola Turbo) mediante ElizaNanoRootRiverV2.
- Bifurcacion controlada con guardas: ramificacion solo en nudos de abanico concretos, con patadas residuales de simplejo, guardas de crestas y cañones y devolucion en lote sin promedio.
- Ventana de adherencia en espacio sigma (ElizaNanoProjectorWindow) con configuracion de brazos A/B/C/D y limite recomendado de fuerza de proyector inferior a 3,0.
- Sonda de validacion de handoff (ElizaNanoHandoffProbe) que aplica una puerta coseno entre la velocidad del tronco y la velocidad Turbo en los sigmas de handoff.
- Emision de kit de pruebas estandar A/B/C/D para comparaciones controladas (ElizaNanoRRArms).
- Transferencia de referencia con RefMod V2: captura unica de K/V, poda a un maximo de 128 tokens de cara y aplicacion por ventanas sigma en cuatro roles con sesgo de clave normalizado por tokens.
- Cuatro presets humanos documentados: Draft Fast (5 pasos, mu 1,35, ventana smoothstep con sigma_lo 0,40, 12,8 s a 1024x1024), Safe Standard (6 pasos, mu 1,15, ancla FP16 sin skipping), Cached 9s Hero (9 pasos, mu 1,15, 21,6 s en caliente) y Root-and-River (4 pasos Raw mas cola Turbo con ventana en ambas etapas).
- Integracion con ComfyUI en instalacion paralela al pack original, sin dependencias de pesos adicionales declaradas.
- No se declaran capacidades de generacion de texto, codigo, matematicas, tool calling, agentes, vision ni audio, porque el objeto no es un modelo de lenguaje.

## Casos de uso

- Experimentacion con muestreadores personalizados en ComfyUI: los nodos permiten sustituir la planificacion de sigmas por un plan RR2 auditado y verificar el handoff con la sonda dedicada antes de medir tiempos de pared.
- Validacion de transferencia de identidad de estilo y estructura en retratos generados: RefMod V2 aplica captura unica de K/V con ventanas sigma por rol, adecuado para pruebas de continuidad de rasgos en tareas de edicion o redibujado con hasta 128 tokens de cara.
- Comparativas controladas A/B/C/D de calidad y tiempo: ElizaNanoRRArms genera el kit de configuracion estandar para lanzar barridos reproducibles entre presets Draft Fast, Safe Standard, Cached 9s Hero y Root-and-River.
- Inspeccion de desviaciones de schedule frente a ComfyUI nativo: util para diagnosticar diferencias de rejilla sigma documentadas en el hallazgo R8 (hasta 0,31 sigma) cuando se migra un flujo existente.
- Desarrollo de nodos que requieran alta de parches en objetos ComfyUI y guarda de timestep: los patrones `_flow_pass`, `add_object_patch` y `args['timestep']` se ofrecen como referencia replicable, aunque pendientes de prueba en GPU T4 real.
- Flujos de generacion rapida en 12,8 s a 1024x1024 con el preset Draft Fast, orientados a iteracion visual no critica donde no se exija un ancla FP16 sin skipping.
- Diagnostico de bifurcaciones inestables: las guardas de crestas y cañones y la prohibicion de promediar hojas sirven para estudiar cancelacion de modos en merges de ramas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor cita evidencias internas: `eliza_rr2` core con 49/49 pruebas unitarias en CPU, 12/12 en metricas y 5/5 en handoff surrogate; los nodos de pegamento figuran como pendientes de validacion en GPU T4 real. Los unicos tiempos declarados son 12,8 s a 1024x1024 para Draft Fast y 21,6 s en caliente para Cached 9s Hero, sin especificar hardware.

## Requisitos de hardware

- VRAM estimada: no disponible; el paquete no publica pesos ni tamanos de modelo, por lo que la VRAM depende del modelo de difusion y del pack ComfyUI-ElizaNano subyacente.
- GPU recomendadas: no disponibles de forma explicita. La model card referencia aceleracion SM75 en el pack original y trabajos de validacion sobre GPU T4 de Kaggle.
- Cabe en GPU de consumo: no disponible con los datos aportados; el entorno descrito (ComfyUI, T4, latentes Wan21) es mas propio de GPU de centro de datos o cloud que de un equipo domestico.
- Opciones de despliegue: ComfyUI con los nodos personalizados ElizaNanoLite, instalados en paralelo a ComfyUI-ElizaNano. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de repositorio.
- Latencia y throughput: 12,8 s a 1024x1024 (Draft Fast) y 21,6 s en caliente (Cached 9s Hero), segun el autor; el kit de pruebas recomendado es `kaggle_rr2_test_kit.ipynb` antes de confiar en los tiempos de pared.

## Comparativa con modelos similares

| Criterio | ComfyUI-ElizaNanoLite | ComfyUI-ElizaNano (pack original) |
|---|---|---|
| Tipo | Paquete de nodos ComfyUI (RR2 add-on) | Paquete de nodos ComfyUI |
| Enfoque | Schedule auditado, ventanas sigma, bifurcacion con guardas, RefMod V2 | Aceleracion SM75 (FastEngine, ApexSM75, DBCacheV2) |
| Instalacion | Paralela e independiente | Original, sin modificar |
| Presets | Root-and-River y ventana en ambas etapas | Draft Fast, Safe Standard, Cached 9s Hero, etc. |
| Licencia | no disponible | no disponible |
| Disponibilidad | Repositorio HF con 0 descargas y 0 likes | Referenciado en la propia model card |

No se identifican en la informacion proporcionada otros proyectos comparables de terceros; por tanto, el resto de alternativas figura como no disponible.

## Limitaciones y advertencias

- No es un modelo de IA: no hay pesos, no hay licencia declarada y no hay idiomas ni pipeline definidos; cualquier evaluacion debe situarlo como codigo de nodos para ComfyUI.
- Los nodos de integracion estan marcados como pendientes de prueba en GPU T4 real (`[NEEDS-LIVE-T4]`) y el autor recomienda validarlos con `kaggle_rr2_test_kit.ipynb` antes de confiar en sus tiempos de pared.
- Transferencia de identidad biometrica limitada: el coseno de identidad base es aproximadamente 0,06 y sube a 0,4594 con un adaptador entrenado por el usuario; una copia fiel de una persona concreta requiere entrenamiento segun el propio autor.
- Lista explicita de configuraciones no recomendadas para calidad: `balanced_5s_F2B4_mu135`, `ultra_fast_5s_F1B3_mu135`, `quality_6s_i8_adaln_noskip`, AdaLN fusionado fuera de DBCacheV2, reequilibrios `detail`/`balanced` para caras, `euler_ancestral` para texto e interfaz, fuerza de proyector superior a 3,0 y ventana de proyector en toda la ejecucion.
- Las bifurcaciones no se promedian para evitar cancelacion de modos; las hojas se devuelven como lote, lo que cambia el contrato de salida de flujos existentes.
- Dependencia de una separacion limpia respecto al pack original: aunque la instalacion es paralela, ambas colecciones se escriben sobre el mismo ComfyUI y los patrones de pegamento son de la familia v2/v213.
- Sin sesgos, tasas de alucinacion, soporte multilingue ni restricciones comerciales verificables dentro de la documentacion aportada; figuran como no disponibles.
- La evidencia de calidad se limita a pruebas unitarias en CPU, metricas internas y sondas de handoff; no hay evaluacion independiente ni resultados de benchmarks publicos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nishiyanto/ComfyUI-ElizaNanoLite
- Kit de pruebas mencionado `kaggle_rr2_test_kit.ipynb`: no disponible como enlace directo en la informacion proporcionada
- Cuaderno de pruebas mencionado `kaggle_rr2_test_kit.ipynb` (verificacion en T4): no disponible como enlace directo en la informacion proporcionada
- Paper, blog, repositorio de GitHub y demo: no disponibles en la informacion proporcionada

# Plus-Ten/draft-head-factors

## Resumen

`Plus-Ten/draft-head-factors` es un repositorio de artefactos auxiliares para decodificacion especulativa, no un modelo de lenguaje completo. Lo publica la organizacion Plus-Ten y contiene los factores de rango bajo (rank 256) de las cabezas de borrador (draft heads) que usan los motores de inferencia de Plus para puntuar el vocabulario durante la generacion de borradores. El drafter puntua todos los tokens a traves del factor, conserva los 1.024 mejores candidatos y obtiene sus logits exactos de la cabeza de borrador.

El repositorio da soporte a dos modelos base de la familia Mistral-5: `mistralai/NemoChonk-Flash-422B-A24B-Preview` y `mistralai/NemoChonk-Nano-95B-A7B-Preview`, ambos con arquitectura de mezcla de expertos (MoE) segun la nomenclatura de sus identificadores (parametricidad activa de 24B sobre 422B en el Flash y de 7B sobre 95B en el Nano). El artefacto pesa 0,3 GB y se distribuye en dos carpetas independientes, una por modelo.

Su relevancia es puramente de rendimiento: al tratarse de borradores descartables, el modelo objetivo verifica cada token propuesto, de modo que estos factores alteran la velocidad de decodificacion y no las respuestas generadas. Resulta util para quien despliegue los motores Plus-Ten correspondientes y quiera arrancar sin acceso de red, ya que el motor puede reconstruir el mismo factor a partir de sus propios prompts de calibracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de lenguaje: factores de rango bajo (rank 256) de cabezas de borrador para decodificacion especulativa, asociados a modelos base MoE |
| Parametros totales | No aplica como modelo autonomo; el repositorio ocupa 0,3 GB en disco. Los modelos base declarados son NemoChonk-Flash-422B-A24B (~422B) y NemoChonk-Nano-95B-A7B (~95B) |
| Parametros activos | No aplica al artefacto; los modelos base declaran 24B (Flash) y 7B (Nano) activos en su nombre |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica (factores en ficheros binarios propios: `lr_a.r0.bin`, `lr_a.r1.bin`, `lr_b.bin`, `lr_a.bin`); el drafter asociado al Flash se publica en FITQ2 3.5 bpw |
| Idiomas soportados | No disponibles |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license: other`, con `LICENSE.md`) |
| Formato de pesos | Binarios propios (`.bin`) mas manifiesto `lr.json` con formas y sumas sha256 |

Desglose por carpeta:

| Carpeta | Modelo objetivo | Ficheros | Tamano |
|---|---|---|---|
| `mistral-5-flash/lr256/` | Mistral-5-Flash-TP2, cabeza del drafter sidecar | `lr_a.r0.bin`, `lr_a.r1.bin` (uno por rank TP2), `lr_b.bin`, `lr.json` | 131 MB |
| `mistral-5-nano/lr256/` | Mistral-5-Nano-TP1-2, cabezas de borrador de NemoChonk-Nano-95B-A7B | `lr_a.bin`, `lr_b.bin`, `lr.json` | 136 MB |

## Arquitectura y entrenamiento

Los modelos base son transformadores con mezcla de expertos, a juzgar por la convencion de nombres de Mistral NemoChonk (`-A24B-` y `-A7B-` indican parametros activos). El artefacto aqui descrito no es entrenable en el sentido habitual: son los factores de rango bajo (rango 256) obtenidos de los estados del drafter de cada modelo a lo largo de un conjunto de calibracion compuesto por respuestas del propio modelo y texto general.

El reparto de ficheros refleja el paralelismo tensor de cada despliegue: en el Flash (TP2) el factor A se parte en dos rangos (`lr_a.r0.bin` y `lr_a.r1.bin`); en el Nano (TP1-2) hay un unico `lr_a.bin`. El campo `lr.json` registra las formas y las sumas sha256 que el motor comprueba antes de usar cada fichero, y el motor lo cachea entre arranques. No se indica en la informacion disponible si hubo etapas de RLHF o DPO, ni el numero de tokens de entrenamiento de los modelos base.

Una parte del conjunto de calibracion es KoAlpaca-v1.1a, cuya model card no declara licencia y se usa bajo los terminos de su creador.

## Capacidades

- Decodificacion especulativa de bajo rango: puntuacion aproximada de todo el vocabulario mediante un factor de rango 256.
- Seleccion de candidatos: el drafter conserva los 1.024 mejores tokens y recupera sus logits exactos de la cabeza de borrador.
- Verificacion por el modelo objetivo: cada token borrador se comprueba, por lo que el factor no cambia el contenido de las respuestas.
- Integracion con motores concretos: `Mistral-5-Flash-TP2` (con sidecar drafter en `Plus-Ten/NemoChonk-Flash-422B-A24B-Preview-FITQ2-3.5bpw-drafter`) y `Mistral-5-Nano-TP1-2`.
- Integridad y cache: descarga fijada a un commit, comprobacion de sha256 por fichero y almacenamiento local para arranques posteriores.
- Modo sin red: el motor reconstruye el mismo factor a partir de sus propios prompts de calibracion.
- No incluye generacion, razonamiento, codigo, vision, tool calling ni capacidades multilingues propias: son del modelo objetivo, no de este artefacto.

## Casos de uso

- Aceleracion de despliegues de Mistral-5-Flash (422B-A24B) en configuracion TP2: el factor de 131 MB alimenta la cabeza del drafter sidecar y reduce el coste por token al permitir borradores rapidos verificados por el modelo grande.
- Aceleracion de despliegues de Mistral-5-Nano (95B-A7B) en TP1-2: el factor de 136 MB puntua el vocabulario del drafter y mejora el throughput de un modelo mas pequeno y mas facil de servir.
- Arranque reproducible en produccion: el motor fija el commit, valida el sha256 de cada `.bin` contra `lr.json` y conserva los ficheros en disco para evitar descargas repetidas en cada reinicio.
- Entornos aislados o sin salida a Internet: el motor puede omitir la descarga y generar on-the-fly el mismo factor con sus prompts de calibracion, con el coste inicial adicional que ello implica.
- Servicios interactivos de baja latencia: al especular sobre los 1.024 tokens mejor puntuados y verificar despues con el modelo objetivo, la latencia por respuesta se reduce sin alterar la salida.
- Agentes de varios pasos donde el coste dominante es la generacion de turnos largos: la decodificacion especulativa amortigua el coste de cada paso sin cambiar el comportamiento del modelo base.
- Auditoria y reproducibilidad de artefactos: los hashes en `lr.json` permiten verificar que el factor sirve no ha sido alterado en una cadena de aprovisionamiento, aunque el contenido generado sea independiente del factor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo declara el efecto esperado: los factores modifican la velocidad de decodificacion, no las respuestas del modelo objetivo.

## Requisitos de hardware

- VRAM del artefacto: no aplica como modelo; en disco ocupa 0,3 GB (131 MB para Flash, 136 MB para Nano) y en memoria es marginal frente a los modelos objetivo.
- Modelos objetivo: Mistral-5-Flash-422B-A24B y Mistral-5-Nano-95B-A7B; la VRAM necesaria para inferencia real no esta disponible en la informacion proporcionada.
- GPU recomendadas: no disponible; los motores referenciados (`Mistral-5-Flash-TP2` y `Mistral-5-Nano-TP1-2`) implican despliegues de 2 ranks en paralelo tensor, lo que en la practica apunta a aceleradores de gama de centro de datos.
- GPU de consumo: no disponible si cabe en RTX 4090 u equivalentes; por el tamano de los modelos base (422B y 95B) es improbable sin cuantizaciones agresivas, dato no confirmado.
- Opciones de despliegue: exclusivamente los motores Plus-Ten referenciados en la model card; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles cuantitativamente; el sidecar drafter asociado al Flash se distribuye en FITQ2 3.5 bpw para reducir su huella.

## Comparativa con modelos similares

No disponible. No hay en la informacion proporcionada descripcion de otros repositorios de factores de cabezas de borrador con los que compararlo.

| Modelo / artefacto | Rol | Tamano | Contexto | Licencia |
|---|---|---|---|---|
| `Plus-Ten/draft-head-factors` | Factores de rango 256 de cabezas de borrador | 0,3 GB | No disponible | Mistral 5 Ecosystem Open-Weight License |
| Alternativas | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo ejecutable: no sirve para generar texto, codigo ni respuestas por si mismo; requiere uno de los motores Plus-Ten y el modelo objetivo correspondiente.
- Solo funciona con las cabezas de borrador y motores referenciados, en sus configuraciones de paralelismo concretas (TP2 para Flash, TP1-2 para Nano); los rangos de `lr_a` estan partidos por rank.
- El repositorio no declara idiomas ni contexto; ninguna de esas especificaciones puede deducirse del artefacto.
- Licencia heredada de los modelos base: Mistral 5 Ecosystem Open-Weight License; conviene revisar `LICENSE.md` antes de cualquier uso comercial.
- El conjunto de calibracion incluye KoAlpaca-v1.1a, sin licencia declarada en su model card; el autor indica que se usa bajo los terminos del creador.
- Al tratarse de artefactos derivados de pesos ajenos, su uso debe respetar los terminos de la licencia del modelo base.
- Riesgo de alucinacion, sesgos y limitaciones de contenido: no evaluables en este artefacto, porque los tokens generados pasan siempre por la verificacion del modelo objetivo.
- Repositorio sin descargas ni likes y con marca temporal de creacion y actualizacion del 30 de diciembre de 2026; la informacion publicada por el autor es escasa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Plus-Ten/draft-head-factors
- Modelo base Flash: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Modelo base Nano: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Drafter sidecar del Flash (FITQ2 3.5 bpw): https://huggingface.co/Plus-Ten/NemoChonk-Flash-422B-A24B-Preview-FITQ2-3.5bpw-drafter
- Motor Mistral-5-Flash-TP2: https://github.com/PlusTen-AI/Mistral-5-Flash-TP2
- Motor Mistral-5-Nano-TP1-2: https://github.com/PlusTen-AI/Mistral-5-Nano-TP1-2
- Licencia (fichero `LICENSE.md` en el repositorio): https://huggingface.co/Plus-Ten/draft-head-factors/blob/main/LICENSE.md

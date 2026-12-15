# Snapkitty/integrity-constraint-governance

## Resumen

`Snapkitty/integrity-constraint-governance` (ICP, Integrity Constraint Governance Protocol) no es un modelo de lenguaje: es un repositorio de codigo fuente que implementa un motor de gobernanza de restricciones de integridad con doble representacion, publicado por el autor Snapkitty (SNAPKITTYWEST) en Hugging Face. El paquete contiene dos capas que imponen los mismos invariantes mediante paradigmas distintos: una capa imperativa en MUMPS (`ICP-DAG.m`, `ICP-GOV.m`) que modela una maquina de estados sobre el global `^ICP`, y una capa declarativa en Answer Set Programming (`ICP-DAG.lp`) que realiza comprobacion SAT/UNSAT con Clingo.

El problema que aborda es el control de flujo de decisiones en sistemas de IA, bio-ML y software: define un contrato de evidencia, prueba, decision, autorizacion, ejecucion y auditoria en el que el rechazo es el comportamiento por defecto y cada nodo debe justificarse. Es relevante para desarrolladores que necesiten trazabilidad y verificacion formal de autorizaciones, aunque su adopcion practica es muy limitada: el repositorio registra 0 descargas y 0 likes, no declara pipeline ni idiomas, y su licencia es una tri-licencia propia (BSL-1.1, AGPL-3.0 y MPL-2.0) con opcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: motor de gobernanza en MUMPS imperativo y Answer Set Programming (Clingo) |
| Parametros totales | No disponible (no es un modelo neuronal) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | snapkitty-tri-license: BSL-1.1 + AGPL-3.0 + MPL-2.0, con licencia comercial opcional |
| Formato de pesos | No disponible (codigo fuente: `.m`, `.lp`, `.pl`) |

## Arquitectura y entrenamiento

No hay entrenamiento ni pesos. La arquitectura se organiza en tres ficheros con roles diferenciados: `ICP-DAG.m` implementa en MUMPS una maquina de estados sobre el global `^ICP`; `ICP-DAG.lp` codifica las restricciones del DAG en Answer Set Programming para que Clingo devuelva SAT (la gobernanza se cumple) o UNSAT (violacion, con parada inmediata); e `ICP-GOV.m` extiende el DAG con actores registrados con ambito tipado, procedencia (origen, ubicacion y hash en todas las afirmaciones), derivacion de evidencia a afirmacion con reglas nombradas, autoridad basada en identidad, ambito y estado, sellado inmutable de decisiones, revocacion auditable, parada de emergencia y un protocolo de anulacion desactivado por defecto que exige traza de auditoria.

El contrato central es una cadena `EVIDENCE --> CLAIM --> PROOF --> DECISION --> AUTHORIZATION --> EXECUTION --> AUDIT` y se declaran diez invariantes: toda arista tiene dos extremos existentes, no hay autoaristas, las afirmaciones desconocidas o contradichas no pueden autorizarse, la ejecucion exige una decision autorizada, la prueba debe referenciar una afirmacion, la politica debe referenciar una restriccion, el fallo de restriccion se propaga a fallo de gobernanza, el fallo de gobernanza impide la ejecucion y un ASP UNSAT implica parada. Se acompaña de un razonador de compatibilidad de licencias en Prolog (`license_policy.pl`, ejecutable con SWI-Prolog).

## Capacidades

- Verificacion declarativa de restricciones de integridad mediante SAT/UNSAT con Clingo.
- Modelado imperativo de maquina de estados sobre el global `^ICP` en MUMPS.
- Registro de actores con ambito tipado y control de autoridad por identidad, ambito y estado.
- Seguimiento de procedencia en afirmaciones mediante origen, ubicacion y hash.
- Derivacion de evidencia a afirmacion con reglas nombradas.
- Sellado inmutable de decisiones y revocacion auditable.
- Parada de emergencia inmediata de la gobernanza.
- Protocolo de anulacion desactivado por defecto con requisito de traza de auditoria.
- Razonamiento de compatibilidad de licencias en Prolog.
- No dispone de generacion de texto, codigo, vision, tool calling ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Auditoria de autorizaciones en pipelines de IA: el motor registra cada decision con procedencia y hash y la sella de forma inmutable, de modo que cualquier ejecucion puede reconstruirse y verificarse a posteriori.
- Control de acceso a ejecucion en sistemas criticos: la regla de que toda ejecucion requiere una decision autorizada y de que un fallo de gobernanza la impide permite bloquear acciones no justificadas antes de que ocurran.
- Validacion de politicas en entornos bio-ML: las restricciones codificadas en ASP se comprueban con Clingo y un resultado UNSAT detiene el proceso, lo que sirve para verificar que un conjunto de hechos cumple las politicas antes de procesar datos sensibles.
- Gestion de revocaciones y anulaciones: el protocolo de anulacion, desactivado por defecto y con traza obligatoria, encaja en flujos donde una decision debe retirarse dejando evidencia auditable.
- Integracion en sistemas legados MUMPS: al estar implementado en MUMPS sobre el global `^ICP`, puede incorporarse a infraestructuras sanitarias o financieras que ya operan sobre ese entorno sin introducir una pila nueva.
- Razonamiento de licencias en productos derivados: el fichero `license_policy.pl` permite consultar la matriz de compatibilidad entre BSL-1.1, AGPL-3.0, MPL-2.0 y la licencia comercial antes de distribuir codigo.
- Verificacion formal de grafos de dependencias: los invariantes de aristas con extremos existentes y ausencia de autoaristas permiten comprobar la consistencia estructural de un DAG de afirmaciones y pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible; no es un modelo neuronal y no requiere GPU para su ejecucion.
- GPU recomendadas: no disponible; el motor se ejecuta en CPU.
- GPU de consumo: no aplica.
- Opciones de despliegue: interprete de MUMPS para `ICP-DAG.m` e `ICP-GOV.m`, Clingo para `ICP-DAG.lp` (`clingo ICP-DAG.lp facts.lp`) y SWI-Prolog para `license_policy.pl` (`swipl -q -t halt -f license_policy.pl -- matrix`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos o herramientas comparables de la misma categoria (motores de gobernanza con verificacion formal en MUMPS y ASP).

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni respuestas; cualquier expectativa de inferencia neuronal es incorrecta.
- El repositorio registra 0 descargas y 0 likes, sin pipeline declarado ni idiomas, lo que indica ausencia de validacion por parte de la comunidad.
- La licencia es una tri-licencia propia con opcion comercial: el uso como servicio gestionado o SaaS queda bajo AGPL-3.0, el uso empresarial sin servicio gestionado bajo BSL-1.1, la modificacion a nivel de fichero bajo MPL-2.0, y eludir el copyleft exige licencia comercial. Es imprescindible revisar `LICENSE.tri` antes de cualquier uso en produccion.
- La licencia BSL-1.1 puede incluir restricciones temporales de uso en produccion; la informacion disponible no detalla la linea temporal de transicion.
- El protocolo de anulacion esta desactivado por defecto, lo que limita la correccion de decisiones ya selladas sin intervencion explicita.
- La dependencia de MUMPS y de Clingo restringe el ecosistema de despliegue y el conjunto de desarrolladores familiarizados con ambas tecnologias.
- No hay datos de rendimiento, latencia ni pruebas de carga publicados.
- El contacto comercial figura en un dominio de correo externo (`belespritdaccord.uk`), dato a verificar antes de establecer relaciones contractuales.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/integrity-constraint-governance
- Repositorio fuente: https://github.com/SNAPKITTYWEST/integrity-constraint-governance
- Licencia: https://huggingface.co/Snapkitty/integrity-constraint-governance/blob/main/LICENSE.tri
- Contacto de licencia comercial: mailto:A.parr@belespritdaccord.uk
